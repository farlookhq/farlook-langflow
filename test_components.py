import unittest
from pathlib import Path
from unittest.mock import patch

import httpx
from lfx.custom.eval import eval_custom_component_code


def component(name, **kwargs):
    path = Path(__file__).parent / "components" / "farlook" / f"{name}.py"
    return eval_custom_component_code(path.read_text())(api_key="test", **kwargs)


class ComponentTest(unittest.IsolatedAsyncioTestCase):
    async def test_tool_mode_exposes_only_public_inputs(self):
        for name, field in (("search", "query"), ("extract", "url")):
            tools = await component(name).to_toolkit()
            self.assertEqual([list(tool.args) for tool in tools], [[field]])

    @patch("httpx.AsyncClient.post")
    async def test_search(self, post):
        post.return_value = httpx.Response(
            200,
            request=httpx.Request("POST", "https://farlook.dev"),
            json={
                "results": [
                    {"title": "Docs", "url": "https://example.org/", "content": "Intro"}
                ]
            },
        )
        search = component("search", query="docs", max_results=2)
        rows = await search.search()
        self.assertEqual(rows[0].get_text(), "Intro")
        self.assertEqual(
            post.call_args.kwargs["json"], {"query": "docs", "max_results": 2}
        )
        self.assertEqual(
            post.call_args.kwargs["headers"]["Authorization"], "Bearer test"
        )
        self.assertTrue(search.get_input("query").tool_mode)

    @patch("httpx.AsyncClient.post")
    async def test_extract(self, post):
        url = "https://example.org/"
        post.return_value = httpx.Response(
            200,
            request=httpx.Request("POST", "https://farlook.dev"),
            json={"data": [{"url": url, "content": {"markdown": "# Page"}}]},
        )
        extract = component("extract", url=url)
        self.assertEqual((await extract.extract()).get_text(), "# Page")
        self.assertEqual(post.call_args.kwargs["json"]["formats"], ["markdown"])
        self.assertTrue(extract.get_input("url").tool_mode)

    @patch("httpx.AsyncClient.post")
    async def test_invalid(self, post):
        with self.assertRaises(ValueError):
            await component("extract", url="file:///example").extract()
        with self.assertRaises(ValueError):
            await component("search", query="q", max_results=11).search()
        post.assert_not_called()

import json
import unittest
from pathlib import Path
from unittest.mock import patch

import httpx

CASES = json.loads(Path(__file__).with_name("cases.json").read_text())


def check(test, call, case):
    method, path = call.args
    test.assertEqual(
        (method, path), (case["method"], "https://farlook.dev" + case["path"])
    )
    test.assertEqual(call.kwargs["headers"]["Authorization"], "Bearer test")
    test.assertEqual(
        call.kwargs["headers"].get("Idempotency-Key"),
        case["args"].get("idempotency_key"),
    )
    test.assertEqual(
        call.kwargs.get("params" if method == "GET" else "json") or {}, case["params"]
    )
    test.assertFalse(call.kwargs.get("json" if method == "GET" else "params"))


import farlook_langflow_api as api
from test_components import component


class ApiTests(unittest.IsolatedAsyncioTestCase):
    @patch("httpx.AsyncClient.request")
    async def test_empty_optional_integer_filters(self, send):
        send.return_value = httpx.Response(
            200, request=httpx.Request("GET", "https://farlook.dev"), json={"ok": True}
        )
        await component("logs").run_operation()
        self.assertEqual(send.call_args.kwargs["params"], {"limit": 10})
        await component("monitor_history", arg_monitor_id="b" * 32).run_operation()
        self.assertEqual(send.call_args.kwargs["params"], {})

    @patch("httpx.AsyncClient.request")
    async def test_all_routes(self, send):
        for k, case in CASES.items():
            with self.subTest(operation=k):
                slug = {"search": "search_full", "extract": "extract_full"}.get(k, k)
                send.return_value = httpx.Response(
                    200,
                    request=httpx.Request("GET", "https://farlook.dev"),
                    json={"marker": k},
                )
                args = {
                    "arg_" + n: ("\n".join(v) if isinstance(v, list) else v)
                    for n, v in case["args"].items()
                }
                if k in api.WRITES:
                    args["allow_writes"] = True
                if k in ["register_webhook", "create_monitor"]:
                    args.update(
                        webhook_url="https://example.org/notify",
                        webhook_secret="s" * 32,
                    )
                node = component(slug, **args)
                result = await node.run_operation()
                self.assertEqual(result.data, {"marker": k})
                check(self, send.call_args, case)
                for i in node.inputs:
                    if getattr(i, "tool_mode", False):
                        self.assertTrue(i.name.startswith("arg_"))
                        self.assertNotIn(k, api.WRITES)
        self.assertEqual(send.call_count, 27)

    def test_guards(self):
        for key in api.WRITES:
            args = CASES[key]["args"]
            with self.assertRaises(ValueError):
                api.build_request(key, args, {})
            with self.assertRaises(ValueError):
                api.build_request(
                    key, dict(args, confirm=False), {"allow_writes": True}
                )
        url = "https://example.org/"
        for key, args in [
            ("batch_extract", {"urls": [url, url]}),
            ("job", {"job_id": "../usage"}),
            ("data_method", {"platform": "../usage", "method": "item"}),
            ("data_call", {"platform": "store", "method": "item", "params_json": "[]"}),
            ("create_monitor", {"url": url, "interval_seconds": 60, "confirm": True}),
            ("get_monitor", {"monitor_id": "wrong"}),
            ("logs", {"cursor": "0"}),
            ("contents", {"ids": [url] * 11, "snapshot_as_of": "2026-01-01"}),
            ("map", {"url": "https://staff:pass@example.org/"}),
            ("research", {"query": "docs", "mode": "other"}),
            (
                "rewind",
                {
                    "url": url,
                    "format": "diff",
                    "snapshot_as_of": "2025-01-03",
                    "compare_as_of": "2025-01-01",
                },
            ),
            (
                "rewind",
                {"url": url, "format": "markdown", "snapshot_as_of": "2025-02-29"},
            ),
            (
                "extract",
                {"url": url, "options_json": '{"url":"https://other.example"}'},
            ),
            ("crawl", {"url": url, "max_pages": 21}),
        ]:
            with self.subTest(key=key), self.assertRaises(ValueError):
                api.build_request(key, args, {"allow_writes": True})

    def test_analysis_options(self):
        args = {
            "url": "https://example.org/",
            "snapshot_as_of": "2026-01-01",
            "format": "markdown_html",
        }
        analysis = {
            "summary": {"query": "cost"},
            "highlights": {"maxCharacters": 12, "semantic": False},
        }
        request = api.build_request(
            "rewind", dict(args, options_json=json.dumps(analysis)), {}
        )[2]
        self.assertEqual(request["formats"], ["markdown", "html"])
        self.assertEqual(request["highlights"], analysis["highlights"])
        for obj in [
            {"summary": {"unknown": 1}},
            {"highlights": {"maxCharacters": 0}},
            {"summary": {"query": "a" * 301}},
        ]:
            with self.assertRaises(ValueError):
                api.build_request(
                    "rewind", dict(args, options_json=json.dumps(obj)), {}
                )

    def test_capture_modes(self):
        for fmt in ("timeline", "markdown", "html"):
            args = {"url": "https://example.org/", "format": fmt}
            if fmt != "timeline":
                args["snapshot_as_of"] = "2026-01-01T12:00:00.000Z"
            self.assertEqual(api.build_request("rewind", args, {})[2]["formats"], [fmt])

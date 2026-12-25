from typing import ClassVar

from farlook_langflow_api import execute
from lfx.custom.custom_component.component import Component
from lfx.io import IntInput, MessageTextInput, Output, SecretStrInput
from lfx.schema import Data


class FarlookCrawl(Component):
    display_name = "Farlook: Start a crawl"
    description = "Read a bounded set of site pages. Returns a job ID. Check the job later; requests reserve credits."
    name = "FarlookCrawl"
    icon = "Globe"
    inputs: ClassVar[list] = [
        SecretStrInput(name="api_key", display_name="API key", required=True),
        MessageTextInput(
            name="arg_url",
            display_name="URL",
            info="Public HTTP(S) URL without credentials.",
            required=True,
            tool_mode=True,
        ),
        IntInput(
            name="arg_max_pages",
            display_name="Max pages",
            info="Max pages Range: 1–20.",
            required=False,
            tool_mode=False,
            value=3,
        ),
        MessageTextInput(
            name="arg_options_json",
            display_name="Options JSON",
            info="Optional JSON object with these fields only: formats, include_raw_html.",
            required=False,
            tool_mode=False,
        ),
        MessageTextInput(
            name="arg_idempotency_key",
            display_name="Idempotency key",
            info="Reuse only when retrying an identical request.",
            required=False,
            tool_mode=False,
        ),
    ]
    outputs: ClassVar[list] = [
        Output(name="result", display_name="Result", method="run_operation")
    ]

    async def run_operation(self) -> Data:
        result = await execute(
            "crawl",
            {
                "url": self.arg_url,
                "max_pages": self.arg_max_pages,
                "options_json": self.arg_options_json,
                "idempotency_key": self.arg_idempotency_key,
            },
            {"api_key": self.api_key},
        )
        return Data(data=result)

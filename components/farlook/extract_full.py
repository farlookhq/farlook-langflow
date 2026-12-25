from typing import ClassVar

from farlook_langflow_api import execute
from lfx.custom.custom_component.component import Component
from lfx.io import MessageTextInput, Output, SecretStrInput
from lfx.schema import Data


class FarlookExtractFull(Component):
    display_name = "Farlook: Extract a page (full response)"
    description = "Turn a page into readable content."
    name = "FarlookExtractFull"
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
        MessageTextInput(
            name="arg_snapshot_as_of",
            display_name="Snapshot as of",
            info="UTC cutoff: YYYY-MM-DD or YYYY-MM-DDTHH:mm:ss.000Z.",
            required=False,
            tool_mode=True,
        ),
        MessageTextInput(
            name="arg_options_json",
            display_name="Options JSON",
            info="Optional JSON object with these fields only: formats, include_raw_html, schema, summary, highlights.",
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
            "extract",
            {
                "url": self.arg_url,
                "snapshot_as_of": self.arg_snapshot_as_of,
                "options_json": self.arg_options_json,
                "idempotency_key": self.arg_idempotency_key,
            },
            {"api_key": self.api_key},
        )
        return Data(data=result)

from typing import ClassVar

from farlook_langflow_api import execute
from lfx.custom.custom_component.component import Component
from lfx.io import BoolInput, MessageTextInput, Output, SecretStrInput
from lfx.schema import Data


class FarlookContents(Component):
    display_name = "Farlook: Read archived pages"
    description = "Read archived pages."
    name = "FarlookContents"
    icon = "Globe"
    inputs: ClassVar[list] = [
        SecretStrInput(name="api_key", display_name="API key", required=True),
        MessageTextInput(
            name="arg_ids",
            display_name="Ids",
            info="1 to 10 public URLs to read from the archive. One per line.",
            required=True,
            tool_mode=True,
        ),
        MessageTextInput(
            name="arg_snapshot_as_of",
            display_name="Snapshot as of",
            info="UTC cutoff: YYYY-MM-DD or YYYY-MM-DDTHH:mm:ss.000Z.",
            required=True,
            tool_mode=True,
        ),
        BoolInput(
            name="arg_text",
            display_name="Text",
            info="Include archived text.",
            required=False,
            tool_mode=True,
            value=True,
        ),
        MessageTextInput(
            name="arg_options_json",
            display_name="Options JSON",
            info="Optional JSON object with these fields only: summary, highlights.",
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
            "contents",
            {
                "ids": self.arg_ids,
                "snapshot_as_of": self.arg_snapshot_as_of,
                "text": self.arg_text,
                "options_json": self.arg_options_json,
                "idempotency_key": self.arg_idempotency_key,
            },
            {"api_key": self.api_key},
        )
        return Data(data=result)

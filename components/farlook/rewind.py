from typing import ClassVar

from farlook_langflow_api import execute
from lfx.custom.custom_component.component import Component
from lfx.io import DropdownInput, MessageTextInput, Output, SecretStrInput
from lfx.schema import Data


class FarlookRewind(Component):
    display_name = "Farlook: Rewind a page"
    description = "Inspect page history."
    name = "FarlookRewind"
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
            name="arg_compare_as_of",
            display_name="Compare as of",
            info="Later UTC cutoff, only for diff.",
            required=False,
            tool_mode=True,
        ),
        DropdownInput(
            name="arg_format",
            display_name="Format",
            info="timeline needs no dates. For diff provide both dates. Choices: markdown, html, markdown_html, timeline, diff.",
            required=False,
            tool_mode=False,
            options=["markdown", "html", "markdown_html", "timeline", "diff"],
            value="timeline",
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
            "rewind",
            {
                "url": self.arg_url,
                "compare_as_of": self.arg_compare_as_of,
                "format": self.arg_format,
                "snapshot_as_of": self.arg_snapshot_as_of,
                "options_json": self.arg_options_json,
                "idempotency_key": self.arg_idempotency_key,
            },
            {"api_key": self.api_key},
        )
        return Data(data=result)

from typing import ClassVar

from farlook_langflow_api import execute
from lfx.custom.custom_component.component import Component
from lfx.io import DropdownInput, MessageTextInput, Output, SecretStrInput
from lfx.schema import Data


class FarlookResearch(Component):
    display_name = "Farlook: Start research"
    description = "Generate a source-linked report. Returns a job ID. Check the job later; requests reserve credits."
    name = "FarlookResearch"
    icon = "Globe"
    inputs: ClassVar[list] = [
        SecretStrInput(name="api_key", display_name="API key", required=True),
        MessageTextInput(
            name="arg_query",
            display_name="Query",
            info="Public search terms or research question.",
            required=True,
            tool_mode=True,
        ),
        DropdownInput(
            name="arg_mode",
            display_name="Mode",
            info="Research reserves credits. Choose mini or pro. Choices: mini, pro.",
            required=False,
            tool_mode=False,
            options=["mini", "pro"],
            value="mini",
        ),
        MessageTextInput(
            name="arg_options_json",
            display_name="Options JSON",
            info="Optional JSON object with these fields only: formats.",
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
            "research",
            {
                "query": self.arg_query,
                "mode": self.arg_mode,
                "options_json": self.arg_options_json,
                "idempotency_key": self.arg_idempotency_key,
            },
            {"api_key": self.api_key},
        )
        return Data(data=result)

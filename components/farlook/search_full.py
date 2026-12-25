from typing import ClassVar

from farlook_langflow_api import execute
from lfx.custom.custom_component.component import Component
from lfx.io import DropdownInput, IntInput, MessageTextInput, Output, SecretStrInput
from lfx.schema import Data


class FarlookSearchFull(Component):
    display_name = "Farlook: Search the web (full response)"
    description = "Find pages across the web."
    name = "FarlookSearchFull"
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
            name="arg_search_depth",
            display_name="Search depth",
            info="Search depth Choices: basic, advanced.",
            required=False,
            tool_mode=False,
            options=["basic", "advanced"],
            value="basic",
        ),
        IntInput(
            name="arg_max_results",
            display_name="Max results",
            info="Max results Range: 1–10.",
            required=False,
            tool_mode=False,
            value=3,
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
            "search",
            {
                "query": self.arg_query,
                "search_depth": self.arg_search_depth,
                "max_results": self.arg_max_results,
                "options_json": self.arg_options_json,
                "idempotency_key": self.arg_idempotency_key,
            },
            {"api_key": self.api_key},
        )
        return Data(data=result)

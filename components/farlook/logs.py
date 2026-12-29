from typing import ClassVar

from farlook_langflow_api import execute
from lfx.custom.custom_component.component import Component
from lfx.io import IntInput, MessageTextInput, Output, SecretStrInput
from lfx.schema import Data


class FarlookLogs(Component):
    display_name = "Farlook: List request logs"
    description = "List request logs."
    name = "FarlookLogs"
    icon = "Globe"
    inputs: ClassVar[list] = [
        SecretStrInput(name="api_key", display_name="API key", required=True),
        IntInput(
            name="arg_limit",
            display_name="Limit",
            info="Limit Range: 1–100.",
            required=False,
            tool_mode=False,
            value=10,
        ),
        MessageTextInput(
            name="arg_cursor",
            display_name="Cursor",
            info="Use next_cursor from the preceding page.",
            required=False,
            tool_mode=True,
        ),
        MessageTextInput(
            name="arg_operation",
            display_name="Operation",
            info="Operation Choices: search_basic, search_advanced, extract, map, crawl, research, batch_extract, website_to_markdown, ai_readiness, social, data, rewind, contents.",
            required=False,
            tool_mode=True,
        ),
        IntInput(
            name="arg_status_code",
            display_name="Status code",
            info="Status code Range: 100–599.",
            required=False,
            tool_mode=True,
            value=None,
        ),
    ]
    outputs: ClassVar[list] = [
        Output(name="result", display_name="Result", method="run_operation")
    ]

    async def run_operation(self) -> Data:
        result = await execute(
            "logs",
            {
                "limit": self.arg_limit,
                "cursor": self.arg_cursor,
                "operation": self.arg_operation,
                "status_code": self.arg_status_code,
            },
            {"api_key": self.api_key},
        )
        return Data(data=result)

from typing import ClassVar
from farlook_langflow_api import execute
from lfx.custom.custom_component.component import Component
from lfx.io import IntInput, MessageTextInput, Output, SecretStrInput
from lfx.schema import Data


class FarlookDataCategories(Component):
    display_name = "Farlook: List Data categories"
    description = (
        "List Data categories visible to the key for free. Reuse filters when paging."
    )
    name = "FarlookDataCategories"
    icon = "Globe"
    inputs: ClassVar[list] = [
        SecretStrInput(name="api_key", display_name="API key", required=True),
        MessageTextInput(
            name="arg_category",
            display_name="Category",
            info="Filter by category ID.",
            required=False,
            tool_mode=True,
        ),
        MessageTextInput(
            name="arg_platform",
            display_name="Platform",
            info="Filter by platform ID.",
            required=False,
            tool_mode=True,
        ),
        MessageTextInput(
            name="arg_q",
            display_name="Q",
            info="Search the catalog.",
            required=False,
            tool_mode=True,
        ),
        IntInput(
            name="arg_limit",
            display_name="Limit",
            info="Page size, 1–100.",
            required=False,
            tool_mode=True,
            value=10,
        ),
        MessageTextInput(
            name="arg_cursor",
            display_name="Cursor",
            info="Catalog next_cursor with the same filters.",
            required=False,
            tool_mode=True,
        ),
    ]
    outputs: ClassVar[list] = [
        Output(name="result", display_name="Result", method="run_operation")
    ]

    async def run_operation(self) -> Data:
        result = await execute(
            "data_categories",
            {
                "category": self.arg_category,
                "platform": self.arg_platform,
                "q": self.arg_q,
                "limit": self.arg_limit,
                "cursor": self.arg_cursor,
            },
            {"api_key": self.api_key},
        )
        return Data(data=result)

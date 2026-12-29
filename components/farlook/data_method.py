from typing import ClassVar
from farlook_langflow_api import execute
from lfx.custom.custom_component.component import Component
from lfx.io import MessageTextInput, Output, SecretStrInput
from lfx.schema import Data


class FarlookDataMethod(Component):
    display_name = "Farlook: Get a Data method"
    description = (
        "Check availability, scope, price and input_schema before calling. Free."
    )
    name = "FarlookDataMethod"
    icon = "Globe"
    inputs: ClassVar[list] = [
        SecretStrInput(name="api_key", display_name="API key", required=True),
        MessageTextInput(
            name="arg_platform",
            display_name="Platform",
            info="Platform ID from the catalog.",
            required=True,
            tool_mode=True,
        ),
        MessageTextInput(
            name="arg_method",
            display_name="Method",
            info="Short method name from the catalog.",
            required=True,
            tool_mode=True,
        ),
    ]
    outputs: ClassVar[list] = [
        Output(name="result", display_name="Result", method="run_operation")
    ]

    async def run_operation(self) -> Data:
        result = await execute(
            "data_method",
            {"platform": self.arg_platform, "method": self.arg_method},
            {"api_key": self.api_key},
        )
        return Data(data=result)

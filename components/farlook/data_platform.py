from typing import ClassVar
from farlook_langflow_api import execute
from lfx.custom.custom_component.component import Component
from lfx.io import MessageTextInput, Output, SecretStrInput
from lfx.schema import Data


class FarlookDataPlatform(Component):
    display_name = "Farlook: Get a Data platform"
    description = "Inspect a platform and its categories for free."
    name = "FarlookDataPlatform"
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
    ]
    outputs: ClassVar[list] = [
        Output(name="result", display_name="Result", method="run_operation")
    ]

    async def run_operation(self) -> Data:
        result = await execute(
            "data_platform", {"platform": self.arg_platform}, {"api_key": self.api_key}
        )
        return Data(data=result)

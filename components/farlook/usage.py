from typing import ClassVar

from farlook_langflow_api import execute
from lfx.custom.custom_component.component import Component
from lfx.io import Output, SecretStrInput
from lfx.schema import Data


class FarlookUsage(Component):
    display_name = "Farlook: Get usage"
    description = "Read your workspace balance."
    name = "FarlookUsage"
    icon = "Globe"
    inputs: ClassVar[list] = [
        SecretStrInput(name="api_key", display_name="API key", required=True)
    ]
    outputs: ClassVar[list] = [
        Output(name="result", display_name="Result", method="run_operation")
    ]

    async def run_operation(self) -> Data:
        result = await execute("usage", {}, {"api_key": self.api_key})
        return Data(data=result)

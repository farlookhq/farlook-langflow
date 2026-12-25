from typing import ClassVar

from farlook_langflow_api import execute
from lfx.custom.custom_component.component import Component
from lfx.io import Output, SecretStrInput
from lfx.schema import Data


class FarlookAuthStatus(Component):
    display_name = "Farlook: Check API key"
    description = "Check your API key."
    name = "FarlookAuthStatus"
    icon = "Globe"
    inputs: ClassVar[list] = [
        SecretStrInput(name="api_key", display_name="API key", required=True)
    ]
    outputs: ClassVar[list] = [
        Output(name="result", display_name="Result", method="run_operation")
    ]

    async def run_operation(self) -> Data:
        result = await execute("auth_status", {}, {"api_key": self.api_key})
        return Data(data=result)

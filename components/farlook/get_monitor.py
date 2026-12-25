from typing import ClassVar

from farlook_langflow_api import execute
from lfx.custom.custom_component.component import Component
from lfx.io import MessageTextInput, Output, SecretStrInput
from lfx.schema import Data


class FarlookGetMonitor(Component):
    display_name = "Farlook: Get a monitor"
    description = "Inspect a monitor and its pages."
    name = "FarlookGetMonitor"
    icon = "Globe"
    inputs: ClassVar[list] = [
        SecretStrInput(name="api_key", display_name="API key", required=True),
        MessageTextInput(
            name="arg_monitor_id",
            display_name="Monitor ID",
            info="32-character monitor ID.",
            required=True,
            tool_mode=True,
        ),
    ]
    outputs: ClassVar[list] = [
        Output(name="result", display_name="Result", method="run_operation")
    ]

    async def run_operation(self) -> Data:
        result = await execute(
            "get_monitor",
            {"monitor_id": self.arg_monitor_id},
            {"api_key": self.api_key},
        )
        return Data(data=result)

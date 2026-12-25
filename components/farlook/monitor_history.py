from typing import ClassVar

from farlook_langflow_api import execute
from lfx.custom.custom_component.component import Component
from lfx.io import IntInput, MessageTextInput, Output, SecretStrInput
from lfx.schema import Data


class FarlookMonitorHistory(Component):
    display_name = "Farlook: Get monitor history"
    description = "Read change history and alert status."
    name = "FarlookMonitorHistory"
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
        IntInput(
            name="arg_before",
            display_name="Before",
            info="Positive next_before value from monitor history. Range: 1–9007199254740991.",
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
            "monitor_history",
            {"monitor_id": self.arg_monitor_id, "before": self.arg_before},
            {"api_key": self.api_key},
        )
        return Data(data=result)

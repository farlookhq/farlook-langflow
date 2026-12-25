from typing import ClassVar

from farlook_langflow_api import execute
from lfx.custom.custom_component.component import Component
from lfx.io import BoolInput, MessageTextInput, Output, SecretStrInput
from lfx.schema import Data


class FarlookCancelJob(Component):
    display_name = "Farlook: Cancel a job"
    description = (
        "Cancel a job. Only on explicit user request with operator permission."
    )
    name = "FarlookCancelJob"
    icon = "Globe"
    inputs: ClassVar[list] = [
        SecretStrInput(name="api_key", display_name="API key", required=True),
        BoolInput(name="allow_writes", display_name="Allow changes", value=False),
        MessageTextInput(
            name="arg_job_id",
            display_name="Job ID",
            info="Job ID returned by a previous operation.",
            required=True,
            tool_mode=False,
        ),
        BoolInput(
            name="arg_confirm",
            display_name="Confirm",
            info="Explicit confirmation. Stopping a monitor also deletes its history.",
            required=False,
            tool_mode=False,
            value=False,
        ),
    ]
    outputs: ClassVar[list] = [
        Output(name="result", display_name="Result", method="run_operation")
    ]

    async def run_operation(self) -> Data:
        result = await execute(
            "cancel_job",
            {"job_id": self.arg_job_id, "confirm": self.arg_confirm},
            {"api_key": self.api_key, "allow_writes": self.allow_writes},
        )
        return Data(data=result)

from typing import ClassVar

from farlook_langflow_api import execute
from lfx.custom.custom_component.component import Component
from lfx.io import MessageTextInput, Output, SecretStrInput
from lfx.schema import Data


class FarlookJob(Component):
    display_name = "Farlook: Get a job"
    description = "Get a job and its result."
    name = "FarlookJob"
    icon = "Globe"
    inputs: ClassVar[list] = [
        SecretStrInput(name="api_key", display_name="API key", required=True),
        MessageTextInput(
            name="arg_job_id",
            display_name="Job ID",
            info="Job ID returned by a previous operation.",
            required=True,
            tool_mode=True,
        ),
    ]
    outputs: ClassVar[list] = [
        Output(name="result", display_name="Result", method="run_operation")
    ]

    async def run_operation(self) -> Data:
        result = await execute(
            "job", {"job_id": self.arg_job_id}, {"api_key": self.api_key}
        )
        return Data(data=result)

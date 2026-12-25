from typing import ClassVar

from farlook_langflow_api import execute
from lfx.custom.custom_component.component import Component
from lfx.io import IntInput, MessageTextInput, Output, SecretStrInput
from lfx.schema import Data


class FarlookJobs(Component):
    display_name = "Farlook: List jobs"
    description = "List background jobs."
    name = "FarlookJobs"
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
            name="arg_job_type",
            display_name="Job type",
            info="Job type Choices: map, crawl, research, batch_extract.",
            required=False,
            tool_mode=True,
        ),
        MessageTextInput(
            name="arg_status",
            display_name="Status",
            info="Status Choices: pending, running, succeeded, failed, cancelled.",
            required=False,
            tool_mode=True,
        ),
    ]
    outputs: ClassVar[list] = [
        Output(name="result", display_name="Result", method="run_operation")
    ]

    async def run_operation(self) -> Data:
        result = await execute(
            "jobs",
            {
                "limit": self.arg_limit,
                "cursor": self.arg_cursor,
                "job_type": self.arg_job_type,
                "status": self.arg_status,
            },
            {"api_key": self.api_key},
        )
        return Data(data=result)

from typing import ClassVar
from farlook_langflow_api import execute
from lfx.custom.custom_component.component import Component
from lfx.io import MessageTextInput, Output, SecretStrInput
from lfx.schema import Data


class FarlookDataCall(Component):
    display_name = "Farlook: Call a Data method"
    description = (
        "Read one available Data page. Check the method first. May spend credits."
    )
    name = "FarlookDataCall"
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
        MessageTextInput(
            name="arg_params_json",
            display_name="Params Json",
            info="JSON object matching input_schema. Use {} for no fields. Include cursor for subsequent pages.",
            required=True,
            tool_mode=True,
        ),
        MessageTextInput(
            name="arg_idempotency_key",
            display_name="Idempotency Key",
            info="Reuse only for an identical retry. Use a fresh key per page.",
            required=False,
            tool_mode=True,
        ),
    ]
    outputs: ClassVar[list] = [
        Output(name="result", display_name="Result", method="run_operation")
    ]

    async def run_operation(self) -> Data:
        result = await execute(
            "data_call",
            {
                "platform": self.arg_platform,
                "method": self.arg_method,
                "params_json": self.arg_params_json,
                "idempotency_key": self.arg_idempotency_key,
            },
            {"api_key": self.api_key},
        )
        return Data(data=result)

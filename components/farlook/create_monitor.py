from typing import ClassVar

from farlook_langflow_api import execute
from lfx.custom.custom_component.component import Component
from lfx.io import BoolInput, IntInput, MessageTextInput, Output, SecretStrInput
from lfx.schema import Data


class FarlookCreateMonitor(Component):
    display_name = "Farlook: Create a monitor"
    description = "Schedule page or site checks. Only on explicit user request with operator permission. Recurring checks use credits."
    name = "FarlookCreateMonitor"
    icon = "Globe"
    inputs: ClassVar[list] = [
        SecretStrInput(name="api_key", display_name="API key", required=True),
        BoolInput(name="allow_writes", display_name="Allow changes", value=False),
        SecretStrInput(name="webhook_url", display_name="Webhook url", required=False),
        SecretStrInput(
            name="webhook_secret", display_name="Webhook secret", required=False
        ),
        SecretStrInput(name="email", display_name="Email", required=False),
        SecretStrInput(name="slack", display_name="Slack", required=False),
        MessageTextInput(
            name="arg_url",
            display_name="URL",
            info="Public HTTP(S) URL without credentials.",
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
        IntInput(
            name="arg_interval_seconds",
            display_name="Interval seconds",
            info="Recurring interval in seconds. Each successful page check uses credits. Range: 300–86400.",
            required=False,
            tool_mode=False,
            value=3600,
        ),
        IntInput(
            name="arg_max_pages",
            display_name="Max pages",
            info="Max pages Range: 1–500.",
            required=False,
            tool_mode=False,
            value=1,
        ),
        BoolInput(
            name="arg_send_alerts",
            display_name="Send alerts",
            info="Use only the alert destinations configured by the operator.",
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
            "create_monitor",
            {
                "url": self.arg_url,
                "confirm": self.arg_confirm,
                "interval_seconds": self.arg_interval_seconds,
                "max_pages": self.arg_max_pages,
                "send_alerts": self.arg_send_alerts,
            },
            {
                "api_key": self.api_key,
                "allow_writes": self.allow_writes,
                "webhook_url": self.webhook_url,
                "webhook_secret": self.webhook_secret,
                "email": self.email,
                "slack": self.slack,
            },
        )
        return Data(data=result)

from typing import ClassVar

import httpx
from lfx.custom.custom_component.component import Component
from lfx.io import IntInput, MessageTextInput, Output, SecretStrInput
from lfx.schema import Data


class FarlookSearch(Component):
    display_name = "Farlook Search"
    description = (
        "Find public sources and return one record per title, URL and excerpt."
    )
    name = "FarlookSearch"
    icon = "Search"
    documentation = "https://farlook.dev/docs/search"
    inputs: ClassVar[list] = [
        SecretStrInput(name="api_key", display_name="Farlook API Key", required=True),
        MessageTextInput(
            name="query", display_name="Query", required=True, tool_mode=True
        ),
        IntInput(
            name="max_results", display_name="Maximum Results", value=3, required=True
        ),
    ]
    outputs: ClassVar[list] = [
        Output(name="sources", display_name="Sources", method="search")
    ]

    async def search(self) -> list[Data]:
        query = self.query.strip()
        if not query or not 1 <= self.max_results <= 10:
            raise ValueError("Enter public keywords and a limit between 1 and 10.")
        key = (
            self.api_key.get_secret_value()
            if hasattr(self.api_key, "get_secret_value")
            else self.api_key
        )
        if not key:
            raise ValueError("Set the Farlook API key.")
        async with httpx.AsyncClient(timeout=60) as client:
            response = await client.post(
                "https://farlook.dev/v1/search",
                headers={"Authorization": f"Bearer {key}"},
                json={"query": query, "max_results": self.max_results},
            )
        response.raise_for_status()
        rows = response.json()["results"]
        self.status = f"{len(rows)} sources"
        return [
            Data(
                data={"title": row["title"], "url": row["url"], "text": row["content"]}
            )
            for row in rows
        ]

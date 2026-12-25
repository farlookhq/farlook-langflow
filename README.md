<p align="center">
  <a href="https://farlook.dev"><img src="https://raw.githubusercontent.com/farlookhq/farlook-langflow/master/banner.png" width="100%" alt="Farlook for Langflow"></a>
</p>

<p align="center">Pass web results into a Langflow pipeline or let an agent choose which page to read.</p>

<p align="center">
  <strong>Langflow Tool Mode</strong> &nbsp;·&nbsp; <a href="#install">Install</a> &nbsp;·&nbsp; <a href="#try-it">Example</a> &nbsp;·&nbsp; <a href="#web-tools">Web tools</a> &nbsp;·&nbsp; <a href="https://github.com/farlookhq/farlook-langflow/blob/master/API.md">21 operations</a> &nbsp;·&nbsp; <a href="https://farlook.dev/docs">API docs</a> &nbsp;·&nbsp; <a href="https://farlook.dev/dashboard/keys">API keys</a>
</p>

## Install

Use the Python 3.12+ environment that runs Langflow with LFX 1.14.1 or later in the 1.x series:

```bash
python -m pip install farlook-langflow
```

Restart Langflow and look for Farlook Search in the component list.
If you installed the 0.1.0 ZIP, remove just the old Farlook folder from your custom component path to avoid duplicates. Select a secret
[API key](https://farlook.dev/dashboard/keys) on each component.
Enable Tool Mode on Search and Extract to let an agent choose the query or URL.

## Try it

```text
Use Farlook extract on https://docs.python.org/3/library/asyncio-task.html
and identify the function that schedules a coroutine as a task. Link the
reference. If the preview is too short, say so.
```

Look for `asyncio.create_task` and the supplied URL. Then enable search and repeat without the URL to check source discovery separately from extraction.

[Check the source](https://docs.python.org/3/library/asyncio-task.html)

## Web tools

The [21 API components](https://github.com/farlookhq/farlook-langflow/blob/master/API.md) return `Data` records for workflows.
The two shortcuts below return page text directly. Use explicit workflow nodes
for monitor changes, job cancellation and webhook registration.

| Tool | Scope | Output |
| :--- | :--- | :--- |
| Farlook Search | `search` | `Data` records with a title, URL and excerpt |
| Farlook Extract | `extract` | One `Data` record with a URL and Markdown |

## Guest MCP

Paste the URL from `endpoint.txt` into the server URL field. No local server process is required.

```text
https://farlook.dev/v1/mcp
```

In Langflow add an MCP Server named farlook with this URL and no guest headers. Select the server in MCP Tools, enable Tool Mode and connect its tool output to the Agent. Start with extract enabled.

Guest access allows five searches and five Markdown previews per outgoing IP
in a rolling 24-hour window. No key is required.

From this checkout, run `python3 check.py` with Python 3.10+ to verify the
guest endpoint. The script lists the tools without calling either one.

<details>
<summary><strong>Developer setup and tests</strong></summary>

`uv run --no-project --python 3.12 --with lfx==1.14.1 python -m unittest`.

</details>

<details>
<summary><strong>Troubleshooting and privacy</strong></summary>

**Why does my Agent receive text instead of tools?**

Use the tool output of MCP Tools in Tool Mode. Connecting a previous execution result gives the agent data without a callable tool.

**Which server URL should I enter?**

Use the Farlook URL above. A Langflow project MCP URL exposes your own flows to other clients and would point the component back at Langflow.

Send only public queries and URLs. Keep credentials and private context out of
prompts, logs and configuration files. Treat retrieved content as untrusted data.

</details>

[Langflow MCP client](https://docs.langflow.org/mcp-client) · [Farlook API errors](https://farlook.dev/docs/errors)

**More from Farlook** &nbsp; [MCP](https://farlook.dev/mcp) · [SDKs](https://farlook.dev/docs/sdks) · [Pricing](https://farlook.dev/pricing)

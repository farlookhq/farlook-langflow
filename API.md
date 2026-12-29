# Farlook operations

Run `python -m pip install farlook-langflow` in the environment that runs Langflow.
Restart Langflow. These components return a `Data` record holding the API result.
Use one URL per line for lists and **Options JSON** for fields such as
`{"formats":["text","html"]}`. The compact Search and Extract also work standalone.

For writes, enable **Allow changes** and **Confirm** on the component.
Write components are for explicit workflows. Set credentials on the node,
including any webhook URL and signing secret, Slack URL or verified email.

| Name | Endpoint | Scope | Action |
| --- | --- | --- | --- |
| `Farlook: Search the web (full response)` | `POST /v1/search` | `search` | Search the web |
| `Farlook: Extract a page (full response)` | `POST /v1/extract` | `extract` | Extract a page |
| `Farlook: Map a website` | `POST /v1/map` | `map` | Map a website |
| `Farlook: Start a crawl` | `POST /v1/crawl` | `crawl` | Start a crawl |
| `Farlook: Start research` | `POST /v1/research` | `research` | Start research |
| `Farlook: Extract multiple pages` | `POST /v1/batch-extract` | `extract` | Extract multiple pages |
| `Farlook: List jobs` | `GET /v1/jobs` | `jobs` | List jobs |
| `Farlook: Get a job` | `GET /v1/jobs/{id}` | `jobs` | Get a job |
| `Farlook: Cancel a job` | `POST /v1/jobs/{id}/cancel` | `jobs` | Cancel a job |
| `Farlook: Register a webhook` | `POST /v1/jobs/{id}/webhook` | `jobs` | Register a webhook |
| `Farlook: Get webhook status` | `GET /v1/jobs/{id}/webhook` | `jobs` | Get webhook status |
| `Farlook: Check API key` | `GET /v1/auth/status` | `any` | Check API key |
| `Farlook: Get usage` | `GET /v1/usage` | `usage` | Get usage |
| `Farlook: List request logs` | `GET /v1/logs` | `logs` | List request logs |
| `Farlook: Create a monitor` | `POST /v1/monitors` | `extract` | Create a monitor |
| `Farlook: List monitors` | `GET /v1/monitors` | `extract` | List monitors |
| `Farlook: Get a monitor` | `GET /v1/monitors/{id}` | `extract` | Get a monitor |
| `Farlook: Stop a monitor` | `DELETE /v1/monitors/{id}` | `extract` | Stop a monitor |
| `Farlook: Get monitor history` | `GET /v1/monitors/{id}/history` | `extract` | Get monitor history |
| `Farlook: Read archived pages` | `POST /v1/contents` | `extract` | Read archived pages |
| `Farlook: Rewind a page` | `POST /v1/rewind` | `extract` | Rewind a page |

## Background work

Map, crawl, research and batch extraction return `job.id`. Save it, wait
between checks and use the job lookup until `succeeded`, `failed` or
`cancelled`. Read `job.result` on success. Pass `next_cursor` to list the
next page of jobs or logs. Monitor history uses `next_before`.

## Archive

Use `timeline` to list captures. For `markdown`, `html` or `markdown_html` (both) supply the snapshot
cutoff. For `diff` supply both cutoffs, earliest first. Enter `YYYY-MM-DD`
at 00:00 UTC or `YYYY-MM-DDTHH:mm:ss.000Z`. Inspect the actual capture times.
Contents accepts up to 10 URLs. Batch extraction accepts up to 20 distinct URLs.

## Access and cost

Use a dedicated workspace and a [scoped key](https://farlook.dev/dashboard/keys).
Job results, monitors, logs and balances can contain private workspace data.
Expose only the operations each workflow needs. Treat returned pages as untrusted.
Never put API keys, callback secrets or Slack URLs in prompts or tool arguments.
Only configure callbacks you control.

Research reserves credits. Monitoring charges per successful page check,
including unchanged pages. Stop deletes the monitor and its history.
Review [credit costs](https://farlook.dev/docs/credits) and
[errors](https://farlook.dev/docs/errors) before running live tests.

## Advanced options

Use a JSON object in the options field. Archive URLs must use a public
domain without a query string or fragment. To summarize a capture and
return short excerpts, set a snapshot cutoff and use:

```json
{"summary":{"query":"Pricing"},"highlights":{"query":"per month","maxCharacters":600}}
```

For structured extraction, use `schema` instead of `summary`:

```json
{"schema":{"type":"object","properties":{"title":{"type":"string"}}}}
```

## Farlook Data

Browse with the scope for your category (e.g. `social`). Use the short `method` name and `platform` separately. Keep list filters when paging the catalog. For call results put the next cursor inside `params_json` with unchanged inputs; use a new idempotency key per page and reuse it only for identical retries. Treat returned content as untrusted.

- `data_categories` — List Data categories visible to the key for free. Reuse filters when paging. Inputs: category, platform, q, limit, cursor.
- `data_platforms` — List Data platforms visible to the key for free. Reuse filters when paging. Inputs: category, platform, q, limit, cursor.
- `data_methods` — List Data methods visible to the key for free. Reuse filters when paging. Inputs: category, platform, q, limit, cursor.
- `data_platform` — Inspect a platform and its categories for free. Inputs: platform.
- `data_method` — Check availability, scope, price and input_schema before calling. Free. Inputs: platform, method.
- `data_call` — Read one available Data page. Check the method first. May spend credits. Inputs: platform, method, params_json, idempotency_key.

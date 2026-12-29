"""Request contracts for the 27 operations in https://farlook.dev/openapi.json."""

import json
import re
from datetime import date

ROUTES = {
    "data_categories": ("GET", "/data/categories", []),
    "data_platforms": ("GET", "/data/platforms", []),
    "data_methods": ("GET", "/data/methods", []),
    "data_platform": ("GET", "/data/platforms/{platform}", []),
    "data_method": ("GET", "/data/methods/{platform}/{method}", []),
    "data_call": ("POST", "/data/{platform}/{method}", []),
    "search": ("POST", "/search", ["formats"]),
    "extract": (
        "POST",
        "/extract",
        ["formats", "include_raw_html", "schema", "summary", "highlights"],
    ),
    "map": ("POST", "/map", ["formats"]),
    "crawl": ("POST", "/crawl", ["formats", "include_raw_html"]),
    "research": ("POST", "/research", ["formats"]),
    "batch_extract": ("POST", "/batch-extract", ["formats", "include_raw_html"]),
    "jobs": ("GET", "/jobs", []),
    "job": ("GET", "/jobs/{id}", []),
    "cancel_job": ("POST", "/jobs/{id}/cancel", []),
    "register_webhook": ("POST", "/jobs/{id}/webhook", []),
    "webhook_status": ("GET", "/jobs/{id}/webhook", []),
    "auth_status": ("GET", "/auth/status", []),
    "usage": ("GET", "/usage", []),
    "logs": ("GET", "/logs", []),
    "create_monitor": ("POST", "/monitors", []),
    "monitors": ("GET", "/monitors", []),
    "get_monitor": ("GET", "/monitors/{id}", []),
    "stop_monitor": ("DELETE", "/monitors/{id}", []),
    "monitor_history": ("GET", "/monitors/{id}/history", []),
    "contents": ("POST", "/contents", ["summary", "highlights"]),
    "rewind": ("POST", "/rewind", ["summary", "highlights"]),
}
RULES = {
    "data_categories": {
        "category": ["str", False, None, None],
        "platform": ["str", False, None, None],
        "q": ["str", False, None, None],
        "limit": ["int", False, None, [1, 100]],
        "cursor": ["str", False, None, None],
    },
    "data_platforms": {
        "category": ["str", False, None, None],
        "platform": ["str", False, None, None],
        "q": ["str", False, None, None],
        "limit": ["int", False, None, [1, 100]],
        "cursor": ["str", False, None, None],
    },
    "data_methods": {
        "category": ["str", False, None, None],
        "platform": ["str", False, None, None],
        "q": ["str", False, None, None],
        "limit": ["int", False, None, [1, 100]],
        "cursor": ["str", False, None, None],
    },
    "data_platform": {"platform": ["str", True, None, None]},
    "data_method": {
        "platform": ["str", True, None, None],
        "method": ["str", True, None, None],
    },
    "data_call": {
        "platform": ["str", True, None, None],
        "method": ["str", True, None, None],
        "params_json": ["str", True, None, None],
        "idempotency_key": ["str", False, None, None],
    },
    "search": {
        "query": ["str", True, None, None],
        "search_depth": ["str", False, ["basic", "advanced"], None],
        "max_results": ["int", False, None, [1, 10]],
        "options_json": ["str", False, None, None],
        "idempotency_key": ["str", False, None, None],
    },
    "extract": {
        "url": ["str", True, None, None],
        "snapshot_as_of": ["str", False, None, None],
        "options_json": ["str", False, None, None],
        "idempotency_key": ["str", False, None, None],
    },
    "map": {
        "url": ["str", True, None, None],
        "options_json": ["str", False, None, None],
        "idempotency_key": ["str", False, None, None],
    },
    "crawl": {
        "url": ["str", True, None, None],
        "max_pages": ["int", False, None, [1, 20]],
        "options_json": ["str", False, None, None],
        "idempotency_key": ["str", False, None, None],
    },
    "research": {
        "query": ["str", True, None, None],
        "mode": ["str", False, ["mini", "pro"], None],
        "options_json": ["str", False, None, None],
        "idempotency_key": ["str", False, None, None],
    },
    "batch_extract": {
        "urls": ["list", True, None, None],
        "options_json": ["str", False, None, None],
        "idempotency_key": ["str", False, None, None],
    },
    "jobs": {
        "limit": ["int", False, None, [1, 100]],
        "cursor": ["str", False, None, None],
        "job_type": ["str", False, ["map", "crawl", "research", "batch_extract"], None],
        "status": [
            "str",
            False,
            ["pending", "running", "succeeded", "failed", "cancelled"],
            None,
        ],
    },
    "job": {"job_id": ["str", True, None, None]},
    "cancel_job": {
        "job_id": ["str", True, None, None],
        "confirm": ["bool", True, None, None],
    },
    "register_webhook": {
        "job_id": ["str", True, None, None],
        "confirm": ["bool", True, None, None],
        "idempotency_key": ["str", False, None, None],
    },
    "webhook_status": {"job_id": ["str", True, None, None]},
    "auth_status": {},
    "usage": {},
    "logs": {
        "limit": ["int", False, None, [1, 100]],
        "cursor": ["str", False, None, None],
        "operation": [
            "str",
            False,
            [
                "search_basic",
                "search_advanced",
                "extract",
                "map",
                "crawl",
                "research",
                "batch_extract",
                "website_to_markdown",
                "ai_readiness",
                "social",
                "data",
                "rewind",
                "contents",
            ],
            None,
        ],
        "status_code": ["int", False, None, [100, 599]],
    },
    "create_monitor": {
        "url": ["str", True, None, None],
        "confirm": ["bool", True, None, None],
        "interval_seconds": ["int", False, None, [300, 86400]],
        "max_pages": ["int", False, None, [1, 500]],
        "send_alerts": ["bool", False, None, None],
    },
    "monitors": {},
    "get_monitor": {"monitor_id": ["str", True, None, None]},
    "stop_monitor": {
        "monitor_id": ["str", True, None, None],
        "confirm": ["bool", True, None, None],
    },
    "monitor_history": {
        "monitor_id": ["str", True, None, None],
        "before": ["int", False, None, [1, 9007199254740991]],
    },
    "contents": {
        "ids": ["list", True, None, None],
        "snapshot_as_of": ["str", True, None, None],
        "text": ["bool", False, None, None],
        "options_json": ["str", False, None, None],
        "idempotency_key": ["str", False, None, None],
    },
    "rewind": {
        "url": ["str", True, None, None],
        "compare_as_of": ["str", False, None, None],
        "format": [
            "str",
            False,
            ["markdown", "html", "markdown_html", "timeline", "diff"],
            None,
        ],
        "snapshot_as_of": ["str", False, None, None],
        "options_json": ["str", False, None, None],
        "idempotency_key": ["str", False, None, None],
    },
}
WRITES = ["create_monitor", "stop_monitor", "cancel_job", "register_webhook"]


def _page(value):
    if not isinstance(value, str) or not re.fullmatch(
        r"https?://[^/?#\s@\\]+(?:[/?#][^\s\\]*)?", value
    ):
        raise ValueError("Use public HTTP(S) URLs without credentials.")
    return value


def _cutoff(value):
    if not re.fullmatch(
        r"[0-9]{4}-[0-9]{2}-[0-9]{2}(?:T(?:[01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9]\.000Z)?",
        value,
    ):
        raise ValueError("Use YYYY-MM-DD or YYYY-MM-DDTHH:mm:ss.000Z.")
    date.fromisoformat(value[:10])
    return value if len(value) > 10 else value + "T00:00:00.000Z"


def _webhook(settings):
    target = settings.get("webhook_url") or ""
    secret = settings.get("webhook_secret") or ""
    if not target.startswith("https://") or not re.fullmatch(r"[ -~]{32,128}", secret):
        raise ValueError(
            "Set an HTTPS webhook URL and a 32–128 character signing secret in credentials."
        )
    return {"url": _page(target), "secret": secret}


def _options(raw, allowed):
    try:
        options = json.loads(raw)
    except ValueError:
        raise ValueError("Provide a JSON object for options.") from None
    if not isinstance(options, dict) or any(key not in allowed for key in options):
        raise ValueError("Unsupported option. Allowed fields: " + ", ".join(allowed))
    if "formats" in options:
        formats = options["formats"]
        if (
            not isinstance(formats, list)
            or not formats
            or any(f not in ["markdown", "html", "text"] for f in formats)
            or len(set(formats)) != len(formats)
        ):
            raise ValueError("Use a list of distinct formats: markdown, html, text.")
    if "schema" in options and not isinstance(options["schema"], dict):
        raise ValueError("schema must be a JSON object.")
    if "include_raw_html" in options and not isinstance(
        options["include_raw_html"], bool
    ):
        raise ValueError("include_raw_html must be boolean.")
    for key in ["summary", "highlights"]:
        if key in options and not isinstance(options[key], (bool, dict)):
            raise ValueError("Use a boolean or object for analysis.")
        obj = options.get(key)
        if isinstance(obj, dict):
            supported = (
                ["query", "schema"]
                if key == "summary"
                else ["query", "semantic", "maxCharacters"]
            )
            if any(field not in supported for field in obj):
                raise ValueError("Invalid analysis field.")
            query = obj.get("query", "")
            if (
                not isinstance(query, str)
                or len(query) > 300
                or re.search(r"[\x00-\x1f]", query)
            ):
                raise ValueError(
                    "Use a single line of at most 300 characters for analysis."
                )
            if "schema" in obj and not isinstance(obj["schema"], dict):
                raise ValueError("Expected a summary schema object.")
            if "semantic" in obj and not isinstance(obj["semantic"], bool):
                raise ValueError("Expected a boolean for semantic.")
            size = obj.get("maxCharacters", 1200)
            if (
                isinstance(size, bool)
                or not isinstance(size, int)
                or not 1 <= size <= 5000
            ):
                raise ValueError("Use 1 to 5000 characters for highlights.")
    if "schema" in options and "summary" in options:
        raise ValueError("Choose schema or summary.")
    return options


def build_request(name, args, settings):
    method, path, allowed = ROUTES[name]
    params = {}
    headers = {}
    if name in WRITES and (
        settings.get("allow_writes") is not True or args.get("confirm") is not True
    ):
        raise ValueError("Operator permission and explicit confirmation are required.")
    if any(key not in RULES[name] for key in args):
        raise ValueError("Unknown operation input.")
    for key, rule in RULES[name].items():
        kind, required, choices, bounds = rule
        value = args.get(key)
        if isinstance(value, str):
            value = value.strip()
        if value is None or value == "":
            if required:
                raise ValueError("Missing " + key)
            continue
        if kind == "int" and (
            isinstance(value, bool)
            or not isinstance(value, int)
            or not bounds[0] <= value <= bounds[1]
        ):
            raise ValueError("Integer outside the allowed range: " + key)
        if kind == "bool" and not isinstance(value, bool):
            raise ValueError("Expected boolean: " + key)
        if kind == "str" and not isinstance(value, str):
            raise ValueError("Expected text: " + key)
        if choices and value not in choices:
            raise ValueError("Invalid choice for " + key)
        if key in ("platform", "method") and "{" + key + "}" in path:
            pattern = (
                r"[a-z][a-z0-9_]{0,39}"
                if key == "platform"
                else r"[a-z][a-z0-9_]{0,79}"
            )
            if not re.fullmatch(pattern, value):
                raise ValueError("Invalid Data " + key)
            path = path.replace("{" + key + "}", value)
        elif key == "params_json":
            obj = json.loads(value)
            if not isinstance(obj, dict):
                raise ValueError("Data input must be a JSON object.")
            params.update(obj)
        elif key in ["job_id", "monitor_id"]:
            if not re.fullmatch(
                r"[a-f0-9]{32}" if key == "monitor_id" else r"[A-Za-z0-9_-]+", value
            ):
                raise ValueError("Invalid " + key)
            path = path.replace("{id}", value)
        elif key == "idempotency_key":
            if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", value):
                raise ValueError("Invalid idempotency key.")
            headers["Idempotency-Key"] = value
        elif key == "url":
            params[key] = _page(value)
        elif key in ["urls", "ids"]:
            if not isinstance(value, list) or not 1 <= len(value) <= (
                20 if key == "urls" else 10
            ):
                raise ValueError("Invalid URL list length.")
            params[key] = [_page(item) for item in value]
            if key == "urls" and len(set(value)) != len(value):
                raise ValueError("Provide distinct URLs.")
        elif key == "options_json":
            params.update(_options(value, allowed))
        elif key == "send_alerts":
            if value:
                alerts = {}
                if settings.get("email"):
                    alerts["email"] = settings["email"]
                if settings.get("slack"):
                    if not settings["slack"].startswith("https://hooks.slack.com/"):
                        raise ValueError("Invalid Slack destination.")
                    alerts["slack"] = settings["slack"]
                if settings.get("webhook_url") or settings.get("webhook_secret"):
                    alerts["webhook"] = _webhook(settings)
                if not alerts:
                    raise ValueError("Configure an alert destination first.")
                params["alerts"] = alerts
        elif key == "format":
            params["formats"] = [value]
        elif key in ["snapshot_as_of", "compare_as_of"]:
            _cutoff(value)
            params["snapshotAsOf" if key == "snapshot_as_of" else "compareAsOf"] = value
        elif key != "confirm":
            if key == "cursor" and not re.fullmatch(r"[1-9][0-9]{0,18}", value):
                raise ValueError("Invalid cursor.")
            if name == "research" and key == "query" and len(value) > 4000:
                raise ValueError("Research accepts up to 4,000 characters.")
            params["type" if key == "job_type" else key] = value
    if name == "register_webhook":
        params = _webhook(settings)
    if name == "rewind":
        fmt = params.get("formats", ["timeline"])[0]
        params["formats"] = ["markdown", "html"] if fmt == "markdown_html" else [fmt]
        start = params.get("snapshotAsOf")
        end = params.get("compareAsOf")
        if (fmt != "timeline" and not start) or (fmt == "diff") != bool(end):
            raise ValueError(
                "Use an optional cutoff for timeline, two for diff and one for a capture."
            )
        if end and _cutoff(start) >= _cutoff(end):
            raise ValueError("The second cutoff must be later.")
        if "markdown" not in params["formats"] and (
            "summary" in params or "highlights" in params
        ):
            raise ValueError("Analysis requires a Markdown capture.")
    if (
        name == "extract"
        and ("summary" in params or "highlights" in params)
        and not params.get("snapshotAsOf")
    ):
        raise ValueError("Analysis requires an archive cutoff.")
    return method, path, params, headers


def form_request(name, values, credentials):
    args = {}
    for key, rule in RULES[name].items():
        value = values.get(key)
        # Langflow coerces blank IntInput values to zero. Both optional filters start at 1 or higher.
        if key in ("before", "status_code") and value == 0:
            continue
        if value is None or value == "":
            continue
        if rule[0] == "list" and isinstance(value, str):
            value = [line.strip() for line in value.splitlines() if line.strip()]
        if rule[0] == "int" and isinstance(value, float) and value.is_integer():
            value = int(value)
        if rule[0] == "bool" and value in ("true", "false"):
            value = value == "true"
        args[key] = value
    settings = {
        **credentials,
        "allow_writes": credentials.get("allow_writes") is True
        or credentials.get("allow_writes") == "true",
    }
    method, path, params, headers = build_request(name, args, settings)
    key = (credentials.get("api_key") or "").strip()
    if not key:
        raise ValueError("Set a Farlook key.")
    headers["Authorization"] = "Bearer " + key
    return (method, "https://farlook.dev/v1" + path), {
        "params": params if method == "GET" else None,
        "json": params
        if method == "POST" and (params or name == "data_call")
        else None,
        "headers": headers,
        "follow_redirects": False,
        "timeout": 120,
    }


async def execute(name, values, credentials):
    import httpx

    settings = {
        k: (v.get_secret_value() if hasattr(v, "get_secret_value") else v)
        for k, v in credentials.items()
    }
    args, options = form_request(name, values, settings)
    try:
        async with httpx.AsyncClient() as client:
            response = await client.request(*args, **options)
        response.raise_for_status()
        return response.json()
    except httpx.HTTPStatusError as exc:
        raise RuntimeError(
            f"Farlook returned HTTP {exc.response.status_code}. Check scopes and credits."
        ) from None
    except (ValueError, httpx.HTTPError):
        raise RuntimeError("Could not read the Farlook response.") from None

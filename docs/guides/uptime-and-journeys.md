# Uptime checks and journeys

**Websites → Uptime** runs checks from the Argus server, on a schedule, against addresses you give it. Everyone in the workspace can read the page; owners and admins (and custom roles with the uptime permission) add, pause and remove checks. A check is down after two failed runs in a row; the alert is the built-in rule **Uptime check failing** (see [Alert rules](alert-rules.md)). Results are kept for 30 days. Addresses on private or local networks are refused. A workspace can have up to 100 checks, run every 1, 5 or 15 minutes.

## Kinds of check

- **Web address:** fetches the URL and expects a status (0 means anything below 400) and optionally some text. It also tracks the certificate's expiry and warns 14 days before.
- **Host and port (TCP):** connects.
- **Journey:** several HTTP steps in a row, such as log in, add to cart, check out.
- **Browser journey:** the same idea in a real browser (Chromium): open pages, fill in forms, click, and check what is on the screen.

## Journeys

A journey is a list of steps, written as JSON in the form, run in order from one place. It stops at the first step that fails and says which one: `step 2 (Log in): HTTP 401`. Each run keeps the time and result of every step, and **Run now** shows them at once. An HTTP journey sends requests only: JavaScript is not run and nothing is rendered (use a browser journey for that).

```json
[
  { "name": "Home page", "url": "https://shop.example.com/", "expect_status": 200,
    "extract": [{ "var": "csrf", "from": "regex", "path": "name=\"csrf\" content=\"([a-z0-9]+)\"" }] },
  { "name": "Log in", "method": "POST", "url": "https://shop.example.com/api/login",
    "headers": { "Content-Type": "application/json", "X-Csrf": "{{csrf}}" },
    "body": "{\"user\":\"monitor\",\"password\":\"{{secret.password}}\"}",
    "expect_status": 200, "json": [{ "path": "user.id" }],
    "extract": [{ "var": "token", "from": "json", "path": "token" }] },
  { "name": "Orders", "url": "https://shop.example.com/api/orders",
    "headers": { "Authorization": "Bearer {{token}}" }, "json": [{ "path": "items[0].id" }], "max_ms": 2000 }
]
```

Each step takes:

| Field | Meaning |
|---|---|
| `name` | Shown in results (required). |
| `method`, `url`, `headers`, `body` | The request. Method is GET (default), POST, PUT, PATCH, DELETE or HEAD. The first step needs a fixed address; later steps can use `{{values}}`. |
| `expect_status` | Exact status; 0 or missing means below 400. |
| `contains`, `not_contains` | Text the response must or must not contain. |
| `json` | Checks on JSON fields: `{"path": "a.b[0].c", "equals": "x"}`; without `equals` the field must exist; `"exists": false` means it must not. |
| `max_ms` | The step fails if it takes longer. |
| `extract` | Values for later steps: `{"var": "token", "from": "json" \| "header" \| "cookie" \| "regex", "path": "..."}`. A regular expression needs one `(group)`. |

Cookies are kept from step to step, as a browser would. Up to 25 steps; each step is limited to 30 seconds and the whole journey to 90.

**Secrets.** Put passwords and tokens in the **Secrets** box, one `NAME=value` per line, and use `{{secret.NAME}}` in steps. They are stored encrypted, never shown again, and removed from anything Argus stores; people who cannot edit checks never see the steps. Give a journey its own low-privilege account: a check that logs in and buys something does it for real, every run.

## Browser journeys

A browser journey runs in a real Chromium, so JavaScript runs, pages render, and you can check what a person would see. The steps are again JSON, run in order, each one an `action`:

```json
[
  { "name": "Open the shop", "action": "goto", "url": "https://shop.example.com/", "expect_status": 200 },
  { "name": "Search", "action": "fill", "selector": "input[name=q]", "value": "socks" },
  { "name": "Submit", "action": "press", "selector": "input[name=q]", "key": "Enter" },
  { "name": "Results show", "action": "assert", "selector": ".results", "text": "socks", "timeout_ms": 8000 },
  { "name": "Sign in", "action": "click", "text": "Sign in" },
  { "name": "Password", "action": "fill", "selector": "input[type=password]", "value": "{{secret.password}}" }
]
```

| Action | What it does |
|---|---|
| `goto` | Opens `url` (`wait`: `load` (default), `domcontentloaded` or `networkidle`; `expect_status`). The first step must be a `goto`. |
| `click` | Clicks `selector`, or the element showing `text`. |
| `fill` | Types `value` into `selector`. |
| `press` | Presses `key` (such as `Enter`) in `selector`, or on the page. |
| `select`, `check`, `uncheck` | Choose an option, tick or untick `selector`. |
| `wait` | Until `selector` or `text` is visible (`gone: true`: until it is not), until the address contains `url_contains`, or a pause of `ms` (up to 10000). |
| `assert` | `selector` is visible (`hidden: true`: it is not), contains `text` or not `not_text`, has the attribute `attr` equal to `equals`; or the page shows `text`, the address contains `url_contains`, the title contains `title_contains`. |
| `extract` | Reads the text (or `attr`) of `selector` into `var`, to use later as `{{var}}`. |

Any step accepts `timeout_ms` (up to 30000, default 15000) and `max_ms` (the step fails if it takes longer). Selectors are CSS, or Playwright selectors such as `text=Sign in` or `role=button[name="Go"]`. There is no step that runs your own JavaScript. Up to 40 steps, 2 minutes for the whole run, a fresh browser (no cookies or storage) every run.

For every page it opens, a run records the time to first byte, first paint, largest paint, when it finished loading and the layout shift, how many requests each step made, which failed, and how many errors the browser console logged. When a step fails, Argus keeps a **screenshot of the page** at that moment (owners and admins can see it; it shows whatever the page showed, so give the check its own account and be careful with pages that echo what you typed).

The browser can only reach the public internet: addresses on private or local networks, and Argus's own network, are refused. A few runs can happen at once; when the browser is busy a run is skipped rather than counted as a failure.

## Limits

One location (the Argus server). Browser journeys use one Chromium at a time per worker slot (two at once), so many frequent browser checks queue; prefer 5 or 15 minutes. A journey cannot reach private addresses. Responses are read up to 1 MB per step.

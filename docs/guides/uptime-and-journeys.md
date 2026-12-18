# Uptime checks and journeys

**Websites → Uptime** runs checks from the Argus server, on a schedule, against addresses you give it. Everyone in the workspace can read the page; owners and admins (and custom roles with the uptime permission) add, pause and remove checks. A check is down after two failed runs in a row; the alert is the built-in rule **Uptime check failing** (see [Alert rules](alert-rules.md)). Results are kept for 30 days. Addresses on private or local networks are refused. A workspace can have up to 100 checks, run every 1, 5 or 15 minutes.

## Kinds of check

- **Web address:** fetches the URL and expects a status (0 means anything below 400) and optionally some text. It also tracks the certificate's expiry and warns 14 days before.
- **Host and port (TCP):** connects.
- **Journey:** several HTTP steps in a row, such as log in, add to cart, check out.

## Journeys

A journey is a list of steps, written as JSON in the form, run in order from one place. It stops at the first step that fails and says which one: `step 2 (Log in): HTTP 401`. Each run keeps the time and result of every step, and **Run now** shows them at once. HTTP only: there is no browser, so JavaScript is not run and nothing is rendered.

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

## Limits

One location (the Argus server). Steps that depend on JavaScript, such as a single-page app that builds its forms in the browser, can only be checked through the HTTP calls the page makes. A journey cannot reach private addresses. Responses are read up to 1 MB per step.

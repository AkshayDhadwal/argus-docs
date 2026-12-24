# Ticketing

Connect Jira, GitHub, GitLab, Linear, ServiceNow, Zendesk or Freshservice, or any tool of your own through a [custom webhook](#custom-webhook), and an incident gets one ticket that stays in step with it.

## Connect a tool

Owners and admins open **Admin → Ticketing**, pick the tool and fill in the address, the project and an API token. Argus tests the connection before it saves anything, and keeps the token encrypted.

| Tool | Project | Token |
|---|---|---|
| Jira | project key such as `OPS`, and the account email | an API token from id.atlassian.com |
| GitHub | `owner/name` | a personal access token with Issues read and write |
| GitLab | project path | an access token with the `api` scope |
| Linear | team key such as `ENG` | a personal API key |
| ServiceNow | instance address and user name | the password or token |
| Zendesk | site address and account email | an API token |
| Freshservice | site address and a requester email | an API key |
| Custom (webhook) | the address your endpoint listens on | a signing secret you choose (at least 16 characters) |

You can also set labels, a Jira issue type and a done transition, and choose a severity from which Argus creates tickets automatically.

## Custom webhook

For a tool that is not listed (Azure DevOps, Asana, Trello, an in-house tracker), choose **Custom (webhook)**. Argus calls an `https://` address of yours; your code does what it likes with the ticket and answers.

**What Argus sends.** A `POST` with a JSON body, once for each step:

| Event | When | Body |
|---|---|---|
| `ticket.ping` | when you connect (to test it) | `{"event": "ticket.ping"}` |
| `ticket.create` | a ticket is made for an incident | `{"event": "ticket.create", "ticket": {"title", "body", "severity", "labels", "incident_id", "incident_url"}}` |
| `ticket.comment` | a note, acknowledgement or other update | `{"event": "ticket.comment", "ticket": {"id"}, "comment": {"text"}}` |
| `ticket.resolve` | the incident is resolved | `{"event": "ticket.resolve", "ticket": {"id"}, "note"}` |

Answer any `2xx`. To `ticket.create` answer with the ticket's id and, if you have one, its link, so Argus can show it and use the id from then on:

```json
{"id": "CASE-9", "url": "https://tickets.example.com/CASE-9"}
```

**Check that a request is from Argus.** Each request has `X-Argus-Timestamp` and `X-Argus-Signature: sha256=<hex>`, where the signature is the HMAC-SHA256 of `<timestamp>.<body>` with your signing secret. Compute it the same way and compare, and refuse old timestamps (a few minutes) so a copied request cannot be replayed. The secret is stored encrypted and never shown again.

**Send changes back.** After you connect, Argus shows a webhook address once. When something happens to the ticket in your tool, `POST` this to it:

```json
{"id": "CASE-9", "status": "resolved", "comment": "restarted the pool", "author": "bob"}
```

`comment` becomes a note on the incident, and `status` of `resolved`, `closed`, `solved` or `done` resolves it (`open` or `reopened` only adds a note; the incident stays as it is). Both fields are optional. The secret address in the URL is what protects this route, so treat it like a password; make a new one from the connector if it leaks.

## Tickets from incidents

On an incident page, **Create ticket** opens one in the tool you pick, or **Link** attaches one that already exists (by its key or number). An incident has at most one ticket per connector.

From then on, notes, acknowledgement and resolution on the incident are posted to the ticket, and resolving the incident closes the ticket. If the tool cannot be reached, the incident shows why and offers **retry now**; Argus also retries by itself with a growing pause.

## Changes in the tool reach Argus

When you connect a tool, Argus shows a webhook address once. Paste it into the tool's webhook settings. A comment on the ticket then becomes a note on the incident, and closing the ticket resolves the incident. Jira, GitHub, GitLab and Linear webhooks work as they are. For ServiceNow, Zendesk and Freshservice, have an automation send `{"id": "<ticket id>", "status": "resolved", "comment": "text"}` to the address. **New webhook address** replaces a leaked one.

Messages that came from the ticket are never sent back to it.

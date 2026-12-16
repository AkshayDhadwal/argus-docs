# Ticketing

Connect Jira, GitHub, GitLab, Linear, ServiceNow, Zendesk or Freshservice, and an incident gets one ticket that stays in step with it.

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

You can also set labels, a Jira issue type and a done transition, and choose a severity from which Argus creates tickets automatically.

## Tickets from incidents

On an incident page, **Create ticket** opens one in the tool you pick, or **Link** attaches one that already exists (by its key or number). An incident has at most one ticket per connector.

From then on, notes, acknowledgement and resolution on the incident are posted to the ticket, and resolving the incident closes the ticket. If the tool cannot be reached, the incident shows why and offers **retry now**; Argus also retries by itself with a growing pause.

## Changes in the tool reach Argus

When you connect a tool, Argus shows a webhook address once. Paste it into the tool's webhook settings. A comment on the ticket then becomes a note on the incident, and closing the ticket resolves the incident. Jira, GitHub, GitLab and Linear webhooks work as they are. For ServiceNow, Zendesk and Freshservice, have an automation send `{"id": "<ticket id>", "status": "resolved", "comment": "text"}` to the address. **New webhook address** replaces a leaked one.

Messages that came from the ticket are never sent back to it.

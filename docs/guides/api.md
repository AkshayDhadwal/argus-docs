# API and API keys

Everything you can see in Argus can be read from a script, and the common actions can be done from one. Use an API key rather than your own sign-in.

## Create a key

Workspace owners open **Admin → API keys**, give the key a name (what will use it), pick a scope and an expiry, and select **Create API key**. The key is shown once; copy it then. Argus keeps only a hash, so a lost key cannot be shown again, only replaced.

| Scope | What the key can do |
|---|---|
| read | Read servers, applications, logs, alerts, incidents, rules, uptime checks, objectives and reports. |
| incidents | Everything in read, plus declare, acknowledge and resolve incidents, set their fields, and record deployments. |
| admin | Everything in incidents, plus change alert rules, uptime checks, objectives, notification channels and incident types, and read the audit log. |

A key never reaches people, other keys, enrollment tokens, agents or devices, whatever its scope. Each key is limited to 600 requests a minute (the answer is 429 with a `Retry-After` header). Revoke a key from the same panel and it stops working at once.

## Use a key

```bash
curl -H "Authorization: Bearer obs_api_…" https://app.onebyphantom.com/api/v1/incidents

curl -X POST -H "Authorization: Bearer obs_api_…" -H "Content-Type: application/json" \
  -d '{"title":"Payments degraded","severity":"high"}' https://app.onebyphantom.com/api/v1/incidents
```

What a key does appears in incident timelines as `key:<name>`.

## Reference

The endpoints and the scope each needs are listed in an OpenAPI file: [app.onebyphantom.com/api/v1/openapi.yaml](https://app.onebyphantom.com/api/v1/openapi.yaml). Import it into Postman, Insomnia or a code generator. Errors are plain text with a 4xx status.

## Outgoing webhooks

To be called when something happens, add a **Signed webhook** under **Admin → Notification channels**. Each delivery carries an `X-Argus-Signature` header: an HMAC-SHA256 of `timestamp.body` using the channel's secret.

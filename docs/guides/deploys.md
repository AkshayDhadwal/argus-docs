# Deploy markers

Report deploys from your CI pipeline so they show up as changes, and as likely causes when an incident follows a deploy.

## Why report deploys

The agent sees what happens on a server: packages, services, config files, reboots. It can't see that a new version of your app went out. When CI reports the deploy:

- It appears on the **Deploys** page, on the Fleet ledger and in the Android app.
- It is linked to the servers you name, so it's pinned on their health strips.
- When an incident starts after a deploy on that server, the deploy is ranked among the [likely causes](incidents-and-alerts.md#likely-causes).

## 1. Create a deploy key

Owners and admins:

1. Open **Admin**, scroll to **Integrations**.
2. Enter a name (for example `github-actions`) and click **Create deploy key**.
3. Copy the key. It's shown only once. It starts with `obs_int_` and has the scope `deploy:write`: it can report deploys and nothing else.

Store the key as a secret in your CI system, for example a GitHub Actions secret named `OBS_DEPLOY_KEY`.

The Integrations list shows each key's name, scopes, when it was created and last used. Click **revoke** to disable a key.

## 2. Add a step to your pipeline

### GitHub Actions

Add this step after your deploy step. It's the same example the **Deploys** page shows:

```yaml
- name: Report deployment
  if: always()
  run: |
    curl -fsS -X POST "https://onebyphantom.com/api/v1/deployments" \
      -H "Authorization: Bearer ${{ secrets.OBS_DEPLOY_KEY }}" \
      -H "Content-Type: application/json" \
      -d "{\"id\":\"${{ github.run_id }}-${{ github.run_attempt }}\",
           \"service\":\"web\", \"environment\":\"production\",
           \"version\":\"${{ github.sha }}\", \"commit\":\"${{ github.sha }}\",
           \"status\":\"${{ job.status == 'success' && 'succeeded' || 'failed' }}\",
           \"repo\":\"${{ github.repository }}\", \"actor\":\"${{ github.actor }}\",
           \"url\":\"${{ github.server_url }}/${{ github.repository }}/actions/runs/${{ github.run_id }}\",
           \"hosts\":[\"web-1\",\"web-2\"]}"
```

Change `service`, `environment` and `hosts` to match your setup. `if: always()` makes the step run even when the deploy failed, so failed deploys are recorded too.

### Any other CI system

Send one HTTP request:

```bash
curl -fsS -X POST "https://onebyphantom.com/api/v1/deployments" \
  -H "Authorization: Bearer $OBS_DEPLOY_KEY" \
  -H "Content-Type: application/json" \
  -d '{"service":"api","version":"1.4.2","environment":"production","status":"succeeded","hosts":["api-1"]}'
```

A successful request returns HTTP 201 with `"status": "recorded"`, plus `hosts_linked` and `hosts_unknown`: how many of the host names matched servers in your workspace.

## Fields

| Field | Required | Description |
|---|---|---|
| `service` | Yes | The service you deployed, for example `web`. |
| `version` | Yes | The version, tag or commit you deployed. |
| `environment` | No | Default `production`. |
| `status` | No | `started`, `succeeded` (default), `failed` or `rolled_back`. |
| `commit` | No | Commit SHA, 7 to 40 hex characters. |
| `repo` | No | Repository name, up to 200 characters. |
| `url` | No | Link to the pipeline run (http or https, up to 500 characters). Shown as a link on the Deploys page. |
| `actor` | No | Who ran it, up to 100 characters. |
| `hosts` | No | Up to 50 server host names, as the agent reports them. Links the deploy to those servers. |
| `id` | No | Idempotency key, up to 100 characters. If CI retries the same request, it's stored once. |
| `started_at`, `finished_at` | No | RFC 3339 timestamps within the last 30 days. Without them, the time of the request is used. |

!!! tip
    Use the host names exactly as they appear in Argus (the **Servers** list). Names that don't match are counted in `hosts_unknown` and aren't linked.

## The Deploys page

**Deploys** lists reported deploys: when, service and environment, version (linked to the pipeline run if you sent `url`), status, servers, commit and who ran it.

## Errors

| Response | Cause |
|---|---|
| 401 | Missing, wrong or revoked key. |
| 400 with a message | A field is missing or invalid; the message names it. |
| 429 | More than 120 events per minute with one key. |

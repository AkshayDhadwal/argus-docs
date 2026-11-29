# Limits and retention

The preview limits on servers and data, how long data is kept, and other limits you may run into.

Argus is free during the preview. These limits apply to self-service workspaces (the ones created by signing up). If you need more, contact support.

## Servers

| Limit | Value |
|---|---|
| Servers per workspace | 5 |

When the workspace is full, Argus refuses new install commands with "Self-service workspaces can connect up to 5 servers during the preview". Remove a server to free a slot. See [Servers](../guides/servers.md#stop-monitoring-or-remove-a-server).

## Daily data limits

Counted per workspace, per UTC day:

| Data | Daily limit |
|---|---|
| Log lines | 2,000,000 lines and 512 MiB (compressed, as received) |
| Metric points | 10,000,000 |

For scale: one busy server sends roughly 1 million log lines and under 1 million metric points a day at the default 30-second interval.

What happens past a limit:

- **Logs:** ordinary log lines are dropped until 00:00 UTC. **Change events are always kept.**
- **Metrics:** metric points are dropped until 00:00 UTC. Servers stay listed, but charts and metric alerts go quiet, and the **Host silent** rule may fire.
- Agents are told the data was refused and don't resend it later.

**Admin → Usage today** shows today's use, the limit, a meter and how much was dropped. Owners and admins get an email when the workspace reaches 80% and 100% of a limit (once per day each).

!!! tip "Staying under the limits"
    Noisy log files use the log limit fastest. Remove them from the collection policy, or raise the metrics interval to 1 or 2 minutes, in **Admin → Agents → Collection policy**.

## Retention

| Data | Kept for |
|---|---|
| Metrics | 90 days, then deleted automatically |
| Log lines | 15 days, then deleted automatically |
| Account, changes, incidents, audit log | While your account or workspace exists |
| Sessions | Until you sign out or the session expires |
| Encrypted backups (disaster recovery only) | Daily backups 35 days; monthly backups 365 days |

The [Privacy Policy](https://onebyphantom.com/privacy) has the authoritative list.

## AI audit

| Limit | Value |
|---|---|
| AI usage per workspace | 300,000 tokens per UTC day (input plus output) |
| Audits running per server | 1 at a time |

Admin shows the current limit and today's use.

## Enrollment tokens

| | Add a server: One | Add a server: Several | Admin → Enrollment tokens |
|---|---|---|---|
| Uses | 1 | 25 | 1 to 1000 |
| Valid for | 1 hour | 24 hours | 1 to 720 hours |

## Links and sessions

| Item | Lifetime |
|---|---|
| Browser session | 12 hours |
| Email confirmation link | 72 hours |
| Password reset link | 1 hour, works once |
| Teammate setup link | 24 hours, works once |
| Two-factor code entry after password | 5 minutes |

## Rate limits

| Action | Limit |
|---|---|
| Failed sign-ins | After 5, sign-in pauses for one minute |
| Wrong two-factor codes | After 5, you need your password again |
| Deploy events | 120 per minute per deploy key |

## Other limits

| Item | Limit |
|---|---|
| Alert rule name | 1 to 100 characters |
| Log pattern text | 1 to 200 characters |
| Snooze | 30 minutes, 1 hour or 4 hours in the app and web UI |
| Hosts per deploy event | 50 |
| Collection policy | Up to 50 paths, each up to 256 characters |
| Label | Up to 50 characters: letters, digits, dot, dash, underscore |
| Workspace name | 1 to 60 characters |
| Log search | Up to 12 words or phrases; ranges up to 7 days |

# Argus documentation

Argus monitors your Linux and Windows servers and records every change made on them next to their health.

When something breaks, the change that most likely caused it is already on the screen: a package upgrade, a service restart, a config edit, a deploy or a reboot. Argus opens an incident, ranks the recent changes as likely causes, and alerts you by email or on your phone.

Argus is at [onebyphantom.com](https://onebyphantom.com). It is free during the preview.

## The 5-minute path

1. **Create an account.** Sign up with your email or with Google. Argus creates a workspace for you. See [Sign up and sign in](getting-started/sign-up.md).
2. **Add a server.** Pick a label and a platform, copy one command, and run it on the server. See [Add a server](getting-started/add-a-server.md).
3. **See your data.** Within about a minute the server appears with CPU, memory, disk, logs and changes. See [Your first hour](getting-started/first-hour.md).
4. **Get alerted.** Confirm your email address so incident alerts reach you. Default alert rules are already on. See [Notifications](guides/notifications.md) and [Alert rules](guides/alert-rules.md).

!!! tip "Try it"
    After the server connects, install or restart something on it (for example `sudo systemctl restart cron`). A pin for that change appears on the fleet ledger within about a minute.

## What Argus does

| Area | What you get |
|---|---|
| Fleet and servers | One health strip per server over time, with every change pinned above it. Charts for CPU, memory, load and network. |
| Changes | Package installs and upgrades, service starts and stops, watched config files, reboots, and deploys you report from CI. |
| Logs | Every server's logs in one search. |
| Services | Web servers, databases, caches and more, detected automatically and monitored with no setup where possible. |
| Incidents | Related alerts on one server become one incident, with likely causes ranked from recent changes. |
| Forecasts and capacity | Warnings before a disk or memory fills up, and a longer-range capacity plan. |
| Security | Findings from logs you already send: suspicious cron jobs and sudo commands, SSH logins from new networks, account changes. |
| Team | Owners, admins, responders and viewers, with an audit log. |

## Where to go next

- [Add a server](getting-started/add-a-server.md) if you haven't yet.
- [Incidents and alerts](guides/incidents-and-alerts.md) to learn how Argus groups problems and ranks causes.
- [How the agent works](agent/how-it-works.md) and [What the agent collects](agent/what-is-collected.md) before you install it on production servers.
- [Security and privacy](security-and-privacy.md) for how your data is handled.
- [Limits and retention](reference/limits-and-retention.md) for the preview limits.
- [FAQ](reference/faq.md) and [Troubleshooting](agent/troubleshooting.md) when something doesn't look right.

## Getting help

Use the **Support** link at the bottom of every Argus page, or go to [onebyphantom.com/support](https://onebyphantom.com/support). Pick a topic and describe the problem. Replies go to your email address, usually within one working day (India time).

To check whether Argus itself is having trouble, see [status.onebyphantom.com](https://status.onebyphantom.com). More in [Service status](reference/status.md).

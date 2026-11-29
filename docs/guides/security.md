# Security findings

Argus reads the logs your agents already send and flags signs of compromise: suspicious commands, new scheduled jobs, unexpected SSH logins and account changes.

This needs no extra setup and no extra rights on the server. Checks run every 5 minutes on each server's cron, sudo, SSH and account logs. It works on Linux servers that send syslog or auth logs, which is the default.

## What Argus looks for

| Finding | Severity | What it means |
|---|---|---|
| Scheduled job or sudo command that downloads and runs code | High | A cron job or sudo command pipes `curl` or `wget` output into a shell, runs decoded base64 text, or opens a reverse shell. This is how malware keeps a foothold. |
| Command that contacts a bare public IP address | Medium | Commands rarely need a raw IP address; malware does, to avoid DNS. Confirm the address is yours. |
| SSH password guessed | High | Someone logged in with a password after failing at least 5 times from the same address in the last 24 hours: a password guessed by brute force. |
| SSH login from a new network | Medium or low | No login for this user came from this network recently. Medium for root and password logins, low for a normal user's key login. |
| New scheduled job | Medium | A cron job the server hadn't run in the previous 7 days. Expected after a deploy or a crontab edit. |
| Account change | Medium | Users or privileged groups changed on the server. |
| SSH accepts passwords and is being guessed | Medium | At least 100 failed password attempts in 24 hours. |

Severity levels:

- **High**: likely compromise, act now. A high finding also opens a critical [incident](incidents-and-alerts.md#security-incidents) and notifies like any incident.
- **Medium**: a security-relevant change to confirm. Shown on the Security page; no incident.
- **Low**: context only. Shown, never notified.

!!! note
    "New" findings need a baseline. SSH logins from new networks are reported once Argus has seen a few days of logins on the server. New cron jobs are reported once it has seen about a week of cron history.

## The Security page

Open **Security** in the top bar. Each finding shows:

- Severity, title, server, how many times it happened, first and last seen.
- What it means and what to do.
- The log line that triggered it.
- A link to its incident, if one was opened.

Each server page also has a **Security** section with that server's open findings.

## Triage a finding

Owners, admins and responders can mark findings:

| Button | Use when |
|---|---|
| **It was us (expected)** | You or a teammate did this on purpose. The finding stays expected if it happens again. |
| **Resolved** | You fixed it. It reopens if it happens again. |
| **Reopen** | You want to look at it again. |

The page shows open findings by default. Click **Show expected and resolved too** to see all.

## What to do about a high finding

1. Open the finding and read the log line.
2. If nobody did this on purpose, treat the server as compromised: disable the job, block the address, and rotate credentials the affected user can read.
3. Check the server, then resolve the finding and its incident.

## Limits

- Findings come from logs. If the logs aren't collected, or an attacker removes them before the agent reads them, Argus can't see the activity.
- This is not a full intrusion detection system. Use it alongside your other security tools.

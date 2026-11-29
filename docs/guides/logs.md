# Logs

Search every server's logs in one place, and narrow down by server, label, source and time.

## Open log search

Click **Logs** in the top bar. Or, from a server page, click **Search this server's logs**.

## Search syntax

| You type | Matches |
|---|---|
| `error` | Lines containing "error" anywhere, ignoring case (also "ERROR" and "errors"). |
| `error timeout` | Lines containing both words. |
| `"connection refused"` | Lines containing that exact phrase. |
| `error -debug` | Lines containing "error" but not "debug". |

You can use up to 12 words or phrases. Leave the box empty to see all lines.

## Filters

- **Server**: one server, or all.
- **Label**: servers with one label (shown when you use labels).
- **Source**: the log file or source the line came from, with how many lines matched each.
- **Kind**:
    - **Log lines** (default): ordinary log lines.
    - **Change events**: the changes the agent recorded (package installs, service starts and stops, config edits, reboots).
    - **Both**.
- **Time range**: last 15 minutes, 1 hour, 6 hours, 24 hours or 7 days.

Click **Search**.

## Reading the results

- A **volume chart** shows matching lines over time. **Click a bar to zoom in** to that time window. Click **clear** to go back to a preset range. Times are in UTC.
- Lines are listed newest first, 100 at a time. Use **Older lines** to page back and **Newest** to return.
- Each line shows the time, the server, the source and the message, with your search words highlighted. Click the server name to show only that server's lines.

## Logs on a service page

Each detected service has a **Logs** panel on its page. It lists the service's log files with how many lines arrived in the last 24 hours, and lets you search them:

- Pick one file or all files.
- Tick **errors only** to see error lines.
- For web servers, Argus hides its own status polling by default. Tick **show Argus status polls** to see it.

If a service logs only to the systemd journal, its lines are in the server's logs instead.

## Which logs are collected

By default the agent collects:

- **Linux:** `/var/log/syslog`, `/var/log/messages`, `/var/log/*.log`, and the systemd journal. Also the log files of services it detects.
- **Windows:** the System and Application event logs.

Admins can add more log files per label. See [What the agent collects](../agent/what-is-collected.md#extra-log-files).

Before log lines are stored, Argus masks values that look like credentials, such as passwords in URLs. IP addresses and email addresses are not masked.

## How long logs are kept

Log lines are kept for 15 days, then deleted automatically. A workspace can store up to 2,000,000 log lines (and 512 MiB) per UTC day. Past that, ordinary lines are dropped until midnight UTC; change events are always kept. See [Limits and retention](../reference/limits-and-retention.md).

## Alerts on log text

To get alerted when a phrase appears in logs, create a **log pattern** rule. See [Alert rules](alert-rules.md#log-pattern-rules).

!!! note
    Log search and log pattern rules match differently. Search ignores case and matches inside words. A log pattern rule matches the word or phrase as you typed it.

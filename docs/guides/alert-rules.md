# Alert rules

The built-in rules, the sensitivity presets, and how to edit rules or add your own.

<!-- video: alert-rules | Open Alert rules, compare the Aggressive, Normal and Relaxed presets and click Use Relaxed; expand Edit on High CPU and change the threshold; then scroll to New rule, create a log pattern rule for "Out of memory" with at least 1 line within 5m, and see it in the list. -->

Every workspace starts with a set of rules that are on by default. Rules apply to every server in the workspace and are checked every 30 seconds. When a rule matches, an alert fires and joins an [incident](incidents-and-alerts.md).

Owners and admins can change rules. Everyone else can view them.

## Built-in rules

| Rule | Kind | Severity | Fires when (Normal) |
|---|---|---|---|
| High CPU | server metric | warning | CPU above 90% for 10 minutes |
| High memory | server metric | warning | Memory above 90% for 10 minutes |
| Disk almost full | server metric | high | The fullest filesystem above 90% for 5 minutes |
| Host silent | server silent | critical | No data from a server for 5 minutes |
| Service restart loop | restart loop | high | One service restarts at least 3 times within 10 minutes |
| Service stopped | service stopped | high | Any discovered service that was running stops, or its unit fails |
| Web 5xx error rate | website errors | high | More than 5% 5xx responses, of at least 20 requests, within 5 minutes, held for 5 minutes |
| Service saturation | service limits | warning | Built-in limits for PostgreSQL and MongoDB connections, Apache workers, RabbitMQ backlog and disk, Memcached and Redis evictions, and HAProxy 5xx, held for 5 minutes |

Read-only images and pseudo filesystems (for example snap mounts) are ignored by the disk rule.

You may also see a built-in **Backup failed or stale** rule. It doesn't apply to your servers and never fires for them.

## Sensitivity presets

At the top of **Alert rules**, choose how quickly Argus should alert you:

| Preset | Summary |
|---|---|
| **Aggressive** | Fastest: website errors in about 2 minutes, a silent server after 2, disk at 85%. More alerts, some of them brief blips. |
| **Normal** | The default: website errors in 5 to 10 minutes, a silent server after 5, disk at 90%. |
| **Relaxed** | Only what lasts: website errors in about 20 minutes, a silent server after 15, disk at 95%. Fewer alerts, later. |

Details per preset:

| Rule | Aggressive | Normal | Relaxed |
|---|---|---|---|
| High CPU | > 80% for 3m | > 90% for 10m | > 95% for 20m |
| High memory | > 85% for 3m | > 90% for 10m | > 95% for 20m |
| Disk almost full | > 85% for 1m | > 90% for 5m | > 95% for 15m |
| Host silent | 2m | 5m | 15m |
| Service restart loop | 2 in 10m | 3 in 10m | 5 in 15m |
| Web 5xx error rate | > 2% of 10 requests in 1m, held 1m | > 5% of 20 in 5m, held 5m | > 10% of 50 in 10m, held 10m |
| Service saturation | held 1m | held 5m | held 15m |

Click **Use Aggressive**, **Use Normal** or **Use Relaxed**. A preset changes only the built-in rules. Rules you created are never touched. If you edit a built-in rule by hand, the panel shows **custom**.

## Edit a rule

Click **Edit** under a rule's name. You can change its name and severity, and the fields of its kind:

| Kind | Fields |
|---|---|
| Server metric | **Above** (threshold) and **For** (how long it must hold, for example `5m`) |
| Log pattern | **Text**, **At least** N lines, **Within** a window |
| Server silent | **No data for** |
| Restart loop | Restarts **at least** N times **Within** a window |
| Website errors | **More than** % 5xx, **Of at least** N requests, **Within**, **Held for** |
| Service limits | **Held for** |

Durations use Go-style units: `30s`, `5m`, `1h`. The **Service stopped** rule has no settings.

To turn a rule off without deleting it, click **enabled · disable** in the State column. Click again to enable it.

## Create a rule

Scroll to **New rule**. Give it a name and a severity (warning, high, critical or info), then pick one kind.

### Log pattern rules

Fires when log lines containing a word or phrase appear often enough on one server.

- **Text**: 1 to 200 characters of plain text. No quotes, `|`, `` ` `` or `\`.
- **At least**: the number of matching lines.
- **Within**: the time window, from 1 minute to 1 hour.

Example: Text `Out of memory`, at least `1` line within `5m`.

!!! note
    A log pattern rule matches the word or phrase as you typed it, including case. Log search is more forgiving (it ignores case). Test your pattern against real lines before relying on it.

### Metric threshold rules

Fires when a server metric stays above (or below) a value.

- **Metric**: CPU %, Memory %, Disk % (fullest filesystem), or Load (5 minutes).
- **Operator**: `>` or `<`.
- **Threshold** and **for** (how long it must hold, up to 24 hours).

Example: Load (5m) `>` `8` for `10m`.

## Limits

| Field | Allowed |
|---|---|
| Name | 1 to 100 characters |
| For | 0 to 24 hours |
| Server silent: no data for | 1 minute to 24 hours |
| Log pattern / website errors window | 1 minute to 1 hour |
| Restart loop window | 1 minute to 24 hours |
| Restart loop count | 1 to 100 |

## Related

- [Incidents and alerts](incidents-and-alerts.md)
- [Notifications](notifications.md)

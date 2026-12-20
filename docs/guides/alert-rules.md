# Alert rules

The built-in rules, the sensitivity presets, and how to edit rules or add your own.

<figure class="argus-video"><video controls preload="none" poster="../../videos/alert-rules.jpg" src="../../videos/alert-rules.mp4"></video><figcaption>Alert rules: presets and your own rules</figcaption></figure>

Every workspace starts with a set of rules that are on by default. Rules apply to every server in the workspace and are checked every 30 seconds. When a rule matches, an alert fires and joins an [incident](incidents-and-alerts.md).

Owners and admins can change rules, as can any member whose [custom role](team-and-roles.md) allows "Create and change alert rules". Everyone else can view them.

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
| Kubernetes workload problems | Kubernetes pods and nodes | high | Crash loops, containers that cannot start, OOM kills, memory limits, pods not ready, NotReady nodes, node pressure and full nodes, held for 3 minutes |
| Kubernetes cluster problems | Kubernetes cluster | high | A workload with fewer ready pods than wanted, a rollout that cannot finish, a volume claim that is not bound, or a Service with no ready endpoint, held for 5 minutes (a rollout in progress finishes within that time without paging anyone) |
| Application errors and latency | application | high | An instrumented application: more than 5% 5xx or p95 over 2000 ms (of at least 20 requests in 5 minutes), a blocked event loop over 500 ms, or no data for 10 minutes; optionally an endpoint slower than usual, or a database or service it calls that is slow |
| SLO error budget burning | SLO | high | A service level objective spends its error budget 14.4 times too fast over an hour, or 6 times too fast over six hours |
| Uptime check failing | uptime | high | An [uptime check](uptime-and-journeys.md) is down for two runs in a row, or a certificate is about to expire |
| Backup failed or stale | backup | high | A backup job reports a failure or has not reported in time (only where backup jobs report) |

Read-only images and pseudo filesystems (for example snap mounts) are ignored by the disk rule.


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

The page shows **Your rules** first, then **Built-in rules**, and inside each group the rules that are firing come first. Above the lists, **New rule** opens the form, and a filter bar (search, kind, severity, state) appears once there are two or more rules.

Click **Edit** under a rule's name; the form opens as a full-width row under it. You can change its name and severity, and the fields of its kind:

| Kind | Fields |
|---|---|
| Server metric | **Above** (threshold) and **For** (how long it must hold, for example `5m`) |
| Log pattern | **Text**, **At least** N lines, **Within** a window |
| Server silent | **No data for** |
| Restart loop | Restarts **at least** N times **Within** a window |
| Website errors | **More than** % 5xx, **Of at least** N requests, **Within**, **Held for** |
| Application | **More than** % 5xx, **Or p95 above**, endpoint p95, slower-than-usual factor and baseline, dependency p95, **Of at least** N requests, **Within**, **Held for**, optionally one service or endpoint |
| Kubernetes | **Held for** |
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

### Application latency or errors rules

Fires for an application instrumented with an Argus SDK. Leave **Only the service** and **Only the endpoint** empty to cover everything.

- **More than** a share of 5xx responses, **or** an endpoint's p95 above a number of milliseconds, **or** an endpoint slower than usual by a factor (the baseline is the previous 24 hours or this time yesterday), **or** a database or service it calls with p95 above a number of milliseconds. Set a value to 0 to switch that part off.
- **Of at least** N requests **within** a window, so a handful of requests cannot trip it.

### Metric threshold rules

Fires when a server metric stays above (or below) a value.

- **Metric**: CPU %, Memory %, Disk % (fullest filesystem), or Load (5 minutes).
- **Operator**: `>` or `<`.
- **Threshold** and **for** (how long it must hold, up to 24 hours).

Example: Load (5m) `>` `8` for `10m`.

## How often would a rule have fired?

The new-rule form and each rule's **Edit** panel have **How often would this have fired?**, with a choice of the last 1, 3, 7 or 14 days. Argus replays the rule against the metrics and logs it holds, using the same "held for" time and clear count as real alerts, and shows how many times it would have fired, for how long, where, and the episodes. Nothing is saved and nobody is notified. Rules that depend on state Argus keeps no history of (live availability, uptime checks, backups, objectives, the Kubernetes inventory) say so. The result is only as good as the data still held.

For **slower than usual**, "usual" can be the previous 24 hours, this time yesterday, or this time a week ago, so a nightly batch or a weekly peak is not reported as a slowdown.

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

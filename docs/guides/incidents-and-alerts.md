# Incidents and alerts

How alerts become incidents, how to read an incident, and how to acknowledge, snooze and resolve it.

<figure class="argus-video"><video controls preload="none" poster="../../videos/incidents.jpg" src="../../videos/incidents.mp4"></video><figcaption>Working an incident: acknowledge, snooze, resolve</figcaption></figure>

## Alerts and incidents

- An **alert** fires when an [alert rule](alert-rules.md) matches on a server, for example CPU above 90% for 10 minutes. Rules are checked every 30 seconds.
- An **incident** groups related alerts. Alerts on the **same server** within 15 minutes join one incident.

Each incident has a severity (info, warning, high or critical: the highest of its alerts) and a status:

| Status | Meaning |
|---|---|
| **open** | Nobody has acknowledged it yet. Argus keeps re-alerting. |
| **acknowledged** | Someone is on it. Re-alerts stop. |
| **resolved** | Closed, by a person or automatically. |

An incident **resolves by itself** when none of its alerts is still firing.

## The Incidents page

**Incidents** lists incidents, open ones first. Switch between **Open**, **All** and **Resolved**. Each row shows severity, status, title, server, when it opened and how many alerts it contains. The **Resource** column says whether the incident is on a server, a cluster or an application (a deleted one says so). When an incident groups several kinds of alert, each kind is listed under its title, worst first, so a disk alert grouped under a service restart is visible without opening it. "pages snoozed" means someone snoozed re-alerts.

If you don't get incident emails, the page reminds you and links to your settings.

## Reading an incident

### What's happening

The alerts in this incident, each **firing** or **cleared**, with since when.

### The server's last 24 hours

The server's health strip. Highlighted pins are changes made shortly before the incident.

### Likely causes

Argus looks at every change recorded on the server in the 2 hours before the incident and ranks them:

- Each candidate shows **what really happened** (facts, such as "nginx 1.24.0 → 1.26.2 (upgrade)") and a likelihood: **likely** or **possible**.
- **How this was scored** shows the parts of the score: timing, the kind of change, and whether it touched this server.
- When no change convincingly explains the problem, Argus says so instead of guessing.
- When nothing changed in those 2 hours, Argus says it has no candidate cause. Check the logs and recent deploys.

!!! note "Inference, not proof"
    The changes really happened. Which one caused the problem is a ranking, not a verdict.

Deploys you report from CI count as changes too. See [Deploy markers](deploys.md).

### More evidence

Depending on the incident you may also see:

- **Busiest processes when it started.**
- **What's different from its peers**: how this server differs from others with the same label. If nothing differs, the cause is probably not configuration drift.
- **Why it's silent** (for servers that stopped reporting): Argus's best explanation with a confidence level. For example: many servers stopped together (a shared problem), the agent still checks in but data doesn't arrive, the server was under memory pressure before going quiet (likely hung or out of memory), or it stopped without warning (down, rebooting, or a network cut).
- **Timeline**: every event on the incident, including who acknowledged, snoozed or resolved it.

### Security incidents

A high-severity [security finding](security.md) opens a critical incident. It shows **What was seen** (the log lines). Check the server, then resolve it. Argus reopens it if the same thing happens again.

## Grouped alerts and splitting

Alerts on the same resource within 15 minutes of each other are grouped into one incident. A later, worse alert raises the incident's severity and notifies again. If a grouped alert has nothing to do with the others, use **Split into its own incident** next to it (owners, admins and responders; not on a resolved incident, and not for the last alert). It becomes a new incident with its own title and severity, and both timelines record the split.

## Acknowledge, snooze and resolve

Owners, admins and responders can act on incidents. Viewers can only read them.

| Action | What it does |
|---|---|
| **Acknowledge** | Marks the incident as being handled. Re-alerts stop. New incidents still alert. |
| **Snooze pages** | Acknowledges the incident (if it's still open) and, for 30 minutes, 1 hour or 4 hours, holds back the alert Argus would send if the incident's severity went up. |
| **Resolve** | Closes the incident. |

Every action is recorded in the incident timeline and the workspace audit log.

### Re-alerts for unacknowledged incidents

While an incident stays **open**, Argus alerts again every 5 minutes, up to 3 more times. Acknowledging, snoozing or resolving stops this. If a more severe alert joins the incident later, Argus raises its severity and alerts again, unless it's snoozed. See [Notifications](notifications.md).

### Resolving while alerts still fire

If you resolve an incident while some of its alerts are still firing, the incident page says so. If they're still firing 10 minutes later, Argus opens a new incident that continues the old one. This gives your fix time to take effect without hiding a live problem.

## On your phone

The Argus Android app shows the same incidents and lets you acknowledge, snooze and resolve them. See [Notifications](notifications.md#mobile-push-android).

## Related

- [Alert rules](alert-rules.md): what fires alerts, and how to tune them.
- [Notifications](notifications.md): who gets told, and how.

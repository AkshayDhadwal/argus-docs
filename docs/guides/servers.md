# Servers

Find a server, read its page, and stop monitoring or remove it when you're done.

## The Servers list

**Servers** lists every server in your workspace, problems first, then the busiest.

| Column | Meaning |
|---|---|
| Status | **healthy**, **alerting** (alerts firing), **incident** (an open incident), **offline** (nothing for 5 minutes), or **not monitored** (monitoring was stopped). |
| Server | Host name and operating system. |
| Label | The label the server joined with. Click it to filter. |
| CPU, Memory, Disk | Current use. Amber from 75%, red from 90%. **CPU is an average over the last 5 minutes across all cores**, with the last minute alone and the time of the newest CPU sample underneath, so a short burst shows lower here than in `top`. Memory is the latest sample. Disk is the fullest filesystem. |
| Incidents | Open incidents, and how many alerts are firing. |
| Changes 24 h | Changes recorded in the last 24 hours. |
| Last data | When the server last reported. |

Search by name or OS, or switch between **All** and **Needs attention**.

## The server page

### Health and charts

- **Last 24 hours**: the server's health strip with every change pinned above it. Drag across it to [explain a window](../getting-started/first-hour.md#explain-a-time-window).
- **Charts**: CPU %, memory used %, load (1 minute) and network bit/s, over 1 h, 6 h or 24 h. Changes are marked on the charts.

The page header shows the OS, CPU architecture, last data time, label and agent version.

### What changed and recent logs

**What changed** lists changes on this server: packages, services, watched config files, reboots and deploys. **Recent logs** shows the latest lines; click **Search this server's logs** to open [Logs](logs.md) filtered to this server.

### Forecast

Short-range warnings from the server's own trend over the last 3 days:

- A disk or memory that **may reach** a limit, with an estimated time and a likely range.
- **Unusual now**: a value that is unusual for this time of day or week.
- **May hang or kill processes within the hour**: signs of memory or IO pressure that often come before a hang.

On a new server the panel says **Insufficient history** and shows the first-data time and when each analysis becomes available. It only says nothing is unusual once there is enough history. Each forecast shows its confidence, the evidence, and what to do. Forecasts need at least 12 hours of history and a clear rising trend. Spikes alone don't count. "Unusual" needs 2 days of history (2 weeks for weekly patterns). A forecast is not a guarantee.

Forecasts also appear as **Predicted risks** on the Fleet page. **Admin → Prediction accuracy** shows how often past forecasts came true.

### Installed services

The agent looks for services every minute: web servers, databases, caches, runtimes and system services. For each one you see:

- Status: running, stopped (with since when), or unit failed.
- Category, number of processes and listening ports.
- What's covered: **detected**, **health check**, **service metrics** (or **needs setup**), and log files.
- Config and log file paths.

Click a service to open its own page: **What Argus monitors** (a checklist verified against the stored data, with **How to fix** steps), traffic for web servers (requests, error rate, latency, status codes, busiest paths, failing requests, top clients), service metrics, CPU and memory of its processes, error lines per minute, its logs, and its changes and alerts over 30 days.

If a service needs setup before Argus can read its metrics, the server page shows **How to enable metrics (safe, read-only)**. See [Monitoring setup and AI audit](monitoring-setup-and-ai.md).

Running something Argus doesn't recognise? Click **Request an integration**. See [Integrations](integrations.md).

### Monitoring setup

What the agent on this server collects per service, proposals to change it, and setup tasks. See [Monitoring setup and AI audit](monitoring-setup-and-ai.md).

### Security

Open security findings for this server. See [Security](security.md).

### Capacity

When this server's disks and memory would reach 85% at their busiest, from daily peaks over 30 to 90 days. See [Capacity](capacity.md).

### Busiest processes

The processes using the most CPU and memory, sampled every minute. Only process names are recorded, never command lines.

On Linux, **Pressure (last 10 s)** shows how much of the time tasks waited for CPU, memory or IO. "Fully stalled" memory or IO is the main early sign of a hang.

### What's different

Argus compares this server with the other servers that share its label: packages, services and watched files. It lists where this server departs from most of its peers. When one server misbehaves and its peers don't, start here.

This needs at least one other server with the same label. Give servers that do the same job the same label to use it.

## Database queries and locks

On a server running **PostgreSQL**, **MySQL** or **MariaDB**, the service page has a **Queries** table: the statements that took the most time in the chosen range, with calls, total time, share of all time, mean and slowest time and rows. PostgreSQL adds how much was served from the cache. MySQL and MariaDB add rows examined, scans that used no index, and temporary tables written to disk (highlighted when a statement examines far more rows than it returns). Charts below show sessions or transactions waiting for a lock, the longest lock wait, and queries running over five minutes (PostgreSQL also shows the longest idle-in-transaction session).

The table shows the 50 slowest statements and **Show all** lists every statement the agent reported (up to 200 per server).

Built-in alerts (in the **Service saturation** rule) tell you when a PostgreSQL session waits over 60 seconds for a lock, sits idle in a transaction over 10 minutes, or two or more queries run over five minutes; and when a MySQL transaction waits over 30 seconds for a lock or two or more statements run over five minutes.

**Turning the statistics on.** If they are off the page says so and shows the steps. PostgreSQL: add `pg_stat_statements` to `shared_preload_libraries` in `postgresql.conf`, restart, then run `CREATE EXTENSION pg_stat_statements;` in any database. MySQL and MariaDB: `performance_schema=ON` under `[mysqld]`, then restart (on by default in MySQL, off by default in MariaDB). Needs agent 0.12.8 or newer with its helper running.

**What is collected.** The agent's helper reads the statistics over the local socket (PostgreSQL as the `postgres` system user, MySQL and MariaDB as root), read only, with no password stored. Statements are shown the way the database normalises them (values replaced). Only SELECT, INSERT, UPDATE, DELETE, MERGE, REPLACE and WITH statements are reported, with comments removed and any quoted value left in the text blanked; other statements (for example one that sets a password) are never sent. Argus's own monitoring queries are left out.

**Reading the numbers.** Figures are increases over the range, so a statement that first appears inside the range counts from its second sample. "Slowest" is the slowest single call since the database's statistics were last reset.

## Change a server's label

In **Admin → Agents**, click **change** next to the label. A new name creates a new label. To rename a label everywhere, use **rename** under **Collection policy**.

## Stop monitoring or remove a server

Owners and admins see a section at the bottom of the server page. Type the server's name to confirm.

1. **Stop monitoring this server.** The agent's certificate is revoked at once, so it stops sending data, and the server's open incidents close. No more alerts fire for it. The server stays listed as **not monitored**.
2. **Remove this server.** Available 2 minutes after you stop monitoring it, or once it has been silent for 15 minutes. It disappears from the fleet with its services and inventory, and its open incidents close. Its change history stays.

Then remove the agent from the server itself: see [Uninstall the agent](../agent/uninstall.md).

To monitor the server again later, reinstall the agent with a new install command.

!!! tip
    Stop monitoring **before** you uninstall the agent or shut a server down for good. A server that simply goes quiet triggers the **Host silent** alert.

You can also revoke an agent in **Admin → Agents → revoke**, and restart its data collection with **restart** (collection pauses for a few seconds).

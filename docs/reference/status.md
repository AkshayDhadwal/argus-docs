# Service status

Check whether Argus itself is working at [status.onebyphantom.com](https://status.onebyphantom.com).

## What the status page shows

The status page checks three components every minute:

| Component | What is checked |
|---|---|
| **Dashboard and API** | The Argus web app at onebyphantom.com answers and is ready. |
| **Metrics and log ingestion** | Telemetry from agents has been stored in the last few minutes. |
| **Agent connections** | The agent endpoint accepts connections. |

The checks run from outside the servers that run Argus, so the status page keeps working during an Argus outage.

## Reading it

- **The headline** sums up all components: **All systems operational**, **Some systems are degraded**, or **Some systems are down**. Under it you see when the last check ran.
- **Each component** shows its current state:
    - **Operational**: the latest checks passed.
    - **Degraded**: a single check failed.
    - **Outage**: 3 checks in a row failed (3 minutes).
  The state shows since when it applies.
- **The 90-day bar** has one segment per day: no downtime, under 1% downtime, 1% or more, or no data. Hover a day for its uptime and minutes down. The overall uptime percentage for 90 days is shown below.
- **Notices** at the top announce an incident, planned maintenance, or other information from the Argus team.

If the checks themselves are delayed by more than 5 minutes, the page warns that the states may be out of date.

The page refreshes every minute.

## During an outage

- **Your agents keep collecting.** They store data on disk and send it once the connection is back. You don't need to do anything on your servers.
- **Alerts may be delayed.** Alert rules run on Argus, so incidents and notifications can be late while Argus is down.
- **Don't reinstall agents.** An outage on Argus's side is not fixed by reinstalling.

Something wrong that isn't shown on the status page? [Contact support](https://onebyphantom.com/support).

## Is it Argus or my server?

| You see | Likely cause | Where to look |
|---|---|---|
| One server shows **offline**, others are fine | That server or its network | [Troubleshooting](../agent/troubleshooting.md) |
| All servers show **offline** at the same time | Argus ingestion or a shared network | The status page; the incident's **Why it's silent** section |
| The Argus web app doesn't load | Argus | The status page |

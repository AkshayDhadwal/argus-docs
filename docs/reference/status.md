# Service status

Check whether Argus itself is working at [status.onebyphantom.com](https://status.onebyphantom.com).

## What the status page shows

The status page checks four components every minute. Each one lists what it covers under its name.

| Component | What is checked | Covers |
|---|---|---|
| **Dashboard and API** | The Argus web app answers and is ready. | Sign-in, the dashboards and the API, for Servers, Kubernetes and Applications. |
| **Metrics and log ingestion** | Telemetry from agents has been stored in the last few minutes. | Data from Servers and Kubernetes agents being received and stored. |
| **Agent connections** | The agent endpoint accepts connections. | Servers and Kubernetes agents connecting securely. |
| **Application telemetry (OTLP)** | The endpoint that application SDKs send to is reachable. | Applications: the SDKs for Node.js, Python, .NET, PHP, Java and Go sending traces, errors and metrics. |

The checks run from outside the servers that run Argus, so the status page keeps working during an Argus outage.

## Reading it

- **The headline** sums up all components: **All systems operational**, **Some systems are degraded**, or **Some systems are down**. Under it you see when the last check ran.
- **Each component** shows its current state:
    - **Operational**: the latest checks passed.
    - **Degraded**: a single check failed.
    - **Outage**: 3 checks in a row failed (3 minutes).
  The state shows since when it applies.
- **The history bar** has one segment per day: no downtime, under 1% downtime, 1% or more, or no data. It covers up to 90 days (the last 45 on a narrow phone screen). The **uptime percentage** under it says which period it covers: "over the last 90 days", or "since" the date that component's checks began, with the number of days measured. A component that started recently, such as Application telemetry, shows its own shorter period.
- **Daily figures**: open the **Daily figures** list under a component for a table with each day's uptime and minutes down, readable with a keyboard or screen reader. Hovering or tapping a bar shows the same for that day.
- **Explained days**: when a day's downtime was a fault in our monitoring rather than a customer outage, the bar is marked, the day is listed under **Past incidents and notes** with the reason, and it is left out of the percentage (the component says how many days were left out).
- **Past incidents and notes** lists outages and explanations for the last 90 days.
- **Notices** at the top announce an incident, planned maintenance, or other information from the Argus team.

If the checks themselves are delayed by more than 5 minutes, the page warns that the states may be out of date.

The page refreshes every minute.

## Get updates

- **By email.** Enter your address under **Get updates** and click **Subscribe**. Argus sends a link to confirm first; nothing else is sent until you click it. After that you get one email when something goes down, one when it is back, and one for each notice we post, including planned maintenance. Every email has an **Unsubscribe** link.
- **By feed.** The status page has an Atom feed at [status.onebyphantom.com/feed.xml](https://status.onebyphantom.com/feed.xml) for feed readers.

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

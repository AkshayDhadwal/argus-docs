# Your first hour

What appears after you connect a server, a cluster or an application, when it appears, and where to find it.

<figure class="argus-video"><video controls preload="none" poster="../../videos/tour-dashboard.jpg" src="../../videos/tour-dashboard.mp4"></video><figcaption>A tour of the fleet ledger, a server page and logs</figcaption></figure>

## What appears when

| When | What you see |
|---|---|
| Within about a minute | The server on **Fleet** and **Servers**, CPU, memory, disk and network, its logs, and its first changes. |
| Every minute | Detected services (web servers, databases, caches, runtimes) and the busiest processes. |
| A few minutes after start | The server's inventory, used by **What's different** to compare it with servers that share its label. |
| Every 5 minutes | Security checks on cron, sudo, SSH and account logs. |
| After 12 hours | Forecasts for disks and memory trending toward full. |
| After 2 days | "Unusual for this time" warnings, once Argus has learned the server's normal day (2 weeks for its normal week). |
| After 14 days | Capacity planning on the **Capacity** page. |

Default alert rules are on from the start. Nothing else needs to be set up.

## The Home page and the Getting started checklist

**Home** (the app's front page) shows one card each for **Servers**, **Kubernetes** and **Applications**: counts, what needs attention, and an **Advanced view** link that opens that product's own dashboard in a new tab. A new workspace's cards offer **Add a server**, **Add a cluster** and **Add an application**.

Until you finish or hide it, Home also shows a **Getting started** checklist:

1. Create your account.
2. **Connect your first server, cluster or application.** The step offers **Add a server**, **Add a cluster** and **Add an application**.
3. **See what changed**: install or restart something on a server to see a change pin appear.
4. **Get alerted when something breaks**: confirm your email address, or sign in on the Argus Android app.
5. **Invite a teammate** (optional).

If you signed up from the Servers, Kubernetes or Applications site, you start on that product's setup page and its dashboard instead of Home.

## The Fleet page

**Fleet** is the advanced Servers view (Home is the front page). It shows every server over the last 1 h, 6 h, 24 h or 7 days.

- **Counters** at the top: servers, healthy, with alerts, not reporting, open incidents, and changes in the time range.
- **What changed and what broke**: one strip of health per server, coloured healthy, warning, critical or not reporting. Every change made on the server is a pin above its strip. When a strip turns red, the pin just before it is usually the reason.
- **Needs attention**: open incidents, servers with alerts firing, and servers that stopped reporting.
- **Latest changes** across all servers.
- **Server cards** with current CPU, memory and disk.

Use the bar at the top to pick the **time range**, filter by **label**, and choose how strips are grouped (**auto**, **by server** or **by label**).

When you come back after a while, a banner sums up what happened since your last visit: changes, incidents opened and resolved, and what's still open.

### Explain a time window

On any ledger, **drag across the strips** to select a time window, or click **Explain the last hour** or **Last 6 hours**. Argus lists what started going wrong in that window and ranks the changes made before each problem. It's the same ranking incidents use. See [Incidents and alerts](../guides/incidents-and-alerts.md#likely-causes).

## The server page

Click a server to open its page. From top to bottom:

- **Last 24 hours**: the server's own health strip with change pins.
- **Charts** for CPU, memory, load and network over 1 h, 6 h or 24 h. Changes show as marks; hover for details.
- **What changed** and **Recent logs**.
- **Forecast**, **Installed services**, **Monitoring setup**, **Security**, **Capacity**, **Busiest processes**, **What's different**.

Each section is explained in [Servers](../guides/servers.md).

## Make sure alerts reach you

1. Confirm your email address (see [Sign up](sign-up.md#confirm-your-email-address)).
2. On your [account page](https://onebyphantom.com/account), keep **Incident alerts** ticked.
3. Optional: an admin can send a test email from **Admin → Users → Send me a test email**.

More in [Notifications](../guides/notifications.md).

## Next steps

- Review the [alert rules](../guides/alert-rules.md) and pick a sensitivity.
- Report deploys from CI so they show up as changes: [Deploy markers](../guides/deploys.md).
- [Invite a teammate](../guides/team-and-roles.md).
- Add more servers. Use the same label for servers that do the same job.

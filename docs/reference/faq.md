# FAQ

Short answers to common questions, with links to the details.

## General

**What does Argus cost?**
It's free during the preview. Nothing is charged unless you explicitly agree to a paid plan, and you'd be told in advance. See the [Terms of Service](https://onebyphantom.com/terms).

**How many servers can I connect?**
Up to 5 per workspace during the preview. See [Limits and retention](limits-and-retention.md).

**Which systems are supported?**
Linux (x86_64 and arm64) and Windows Server 2019 and newer. No macOS yet. See [Supported platforms](supported-platforms.md).

**Is there a Kubernetes integration?**
Yes. A DaemonSet puts an agent on every Linux node and adds a cluster view of pods, workloads, events and deploys. See [Supported platforms](supported-platforms.md#containers-and-kubernetes).

## The agent

**Does the agent run as root?**
On Linux, no. It runs as the `obs-agent` user. On systemd hosts a small root helper gives it read-only views of Docker and HAProxy and creates read-only database monitoring users. On Windows the service runs as LocalSystem. See [How the agent works](../agent/how-it-works.md).

**Do I need to open any ports?**
No inbound ports. The server needs outbound HTTPS to `onebyphantom.com` and outbound TCP 17443 to the agent endpoint in your install command. See [Add a server](../getting-started/add-a-server.md#before-you-start).

**How much CPU and memory does it use?**
On systemd hosts it's capped at 20% of one core and 300 MB of memory, at a lower priority than your services.

**Does it read my config files?**
It records a fingerprint (hash, size, owner, permissions, modification time) so Argus knows a file changed. The contents never leave the server. See [What the agent collects](../agent/what-is-collected.md).

**Does it change anything on my server?**
The installer creates the `obs-agent` user and service. On systemd hosts the helper may create a read-only `argus_monitor` database user and add a localhost-only nginx status page; both can be turned off. Nothing else. The AI audit never changes your server. See [How the agent works](../agent/how-it-works.md#the-helper-linux).

**What happens if Argus is down?**
Agents keep collecting and buffer data on disk, then send it when the connection is back. Check [status.onebyphantom.com](https://status.onebyphantom.com). See [Service status](status.md).

**Does the agent update itself?**
Only when an owner or admin chooses a version for a label in Admin. Releases are signed, and a bad update rolls back by itself. See [Updates](../agent/updates.md).

**How do I remove it?**
Stop monitoring the server in Argus, then run the uninstaller. See [Uninstall](../agent/uninstall.md).

**I reinstalled a server and it appears twice.**
Each install with a new identity is a new agent. Stop monitoring and remove the old entry from its server page.

## Alerts and incidents

**Which alerts are on by default?**
High CPU, high memory, disk almost full, host silent, service restart loop, service stopped, web 5xx error rate and service saturation. See [Alert rules](../guides/alert-rules.md).

**I get too many alerts.**
Switch the sensitivity to **Relaxed** on the Alert rules page, raise individual thresholds, or disable rules you don't need.

**I don't get alert emails.**
Confirm your email address and tick **Incident alerts** on your account page. Check spam. See [Notifications](../guides/notifications.md).

**Can I send alerts to Slack, PagerDuty or a webhook?**
Yes. Under **Admin → Notifications**, connect Slack (with buttons and `@Argus` chat), Microsoft Teams, Discord, Google Chat, PagerDuty, Opsgenie or your own signed webhook, and choose the lowest severity each one gets. See [Slack](../guides/slack.md) and [Notifications](../guides/notifications.md#chat-and-paging-channels).

**Can I get alerts on my phone?**
Yes, with the Argus Android app. See [Notifications](../guides/notifications.md#mobile-push-android).

**Can alert rules apply to only some servers?**
No. Rules apply to every server in the workspace.

**How does Argus know what caused an incident?**
It ranks the changes recorded on the server in the 2 hours before the incident by timing, kind of change and whether it touched that server. It's a ranking, not proof, and it says when no change fits. See [Incidents and alerts](../guides/incidents-and-alerts.md#likely-causes).

## Account and team

**Can I sign in with Google?**
Yes: **Continue with Google** on the sign-in page. The Android app needs a password; set a password on your [account page](../guides/account-and-workspace.md) (within 15 minutes of signing in with Google). See [Sign up](../getting-started/sign-up.md).

**How do I invite a teammate?**
In **Admin → Users**. New people get a one-time setup link by email. See [Team and roles](../guides/team-and-roles.md).

**I belong to two workspaces. How do I switch?**
There's no workspace switcher yet. You sign in to one of them. Use a separate account for each workspace if you need both.

**How do I delete my account or workspace?**
On your account page, under **Delete my account**. If you're the only owner, the workspace is deleted too. See [Account and workspace](../guides/account-and-workspace.md#delete-your-account).

## Data

**How long is data kept?**
Metrics 90 days, logs 15 days. Changes, incidents and the audit log are kept while the workspace exists. See [Limits and retention](limits-and-retention.md).

**Where is my data stored?**
On a server in Germany, with encrypted backups in Frankfurt. See [Security and privacy](../security-and-privacy.md).

**Is my data used to train AI?**
No.

**Can I export my data?**
Yes: **Download my data** on your account page gives a JSON file. Metrics and log lines aren't included.

## Help

**How do I contact support?**
Use the **Support** link at the bottom of any Argus page. Replies usually come within one working day (India time).

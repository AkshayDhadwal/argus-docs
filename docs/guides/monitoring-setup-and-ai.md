# Monitoring setup and AI audit

How Argus decides what to monitor on each server, how to approve changes to it, and how the optional AI audit helps.

<figure class="argus-video"><video controls preload="none" poster="../../videos/monitoring-setup.jpg" src="../../videos/monitoring-setup.mp4"></video><figcaption>Discovered services and the Monitoring setup panel</figcaption></figure>

## Service discovery

The agent looks for known services on the server every minute: web servers, databases, caches, message brokers, runtimes and system services. It uses installed packages, running processes, systemd units and listening ports.

For each service it finds, the agent's built-in rules decide what to collect: process health, CPU and memory, log files, and service metrics where a collector exists and needs no login or one is available. You see the result under **Installed services** on the server page. See [Integrations](integrations.md) for the list of services.

!!! note
    Detection of services needs agent 0.5.0 or newer.

### The helper does common setup for you (Linux)

On systemd hosts, the installer adds a small root service, `obs-agent-helper`. So that common services are monitored with no setup, it:

- Gives the agent a **read-only** view of the Docker API and the HAProxy stats socket.
- Creates a **read-only** database user called `argus_monitor` on PostgreSQL and MySQL/MariaDB, when it can sign in as the local admin the way the distribution sets it up (PostgreSQL's `postgres` user, MySQL's root over the socket). The password is random and stays on the server in `/etc/obs-agent/credentials/`. If the admin needs a password, nothing happens and Argus shows the manual steps instead.
- Adds a local status page for **nginx** on `127.0.0.1:8098` (loopback only) as a new file `/etc/nginx/conf.d/argus-status.conf`, without editing existing files. It acts only if nginx includes `conf.d`, no status page answers yet and the port is free. It reloads nginx gracefully, and removes the file again if the page doesn't answer. The new file appears on the change ledger.

To opt out:

| What | How |
|---|---|
| Database users | Install with `--no-db-users`, or create `/etc/obs-agent/credentials/<service>.disabled` |
| nginx status page | Create `/etc/obs-agent/nginx-status.disabled` |

More in [How the agent works](../agent/how-it-works.md#the-helper-linux).

## The Monitoring setup panel

Each server page has a **Monitoring setup** section. It shows what the agent on this server collects per service, and lets owners and admins change it safely.

### Current configuration

A table of services with:

- **Metrics**: the collector used, or "process + logs" when there's no metrics collector.
- **Endpoint**: where the agent reads metrics. Always a local address on the server (loopback or a local socket), never a remote one.
- **Logs**: how many log files are collected.
- **Status**: **collect**, or **waits for:** a setup task.

"None yet: the agent uses its own built-in rules" means nobody has approved a configuration for this server. That's fine: the built-in rules apply. Services that the configuration doesn't mention keep the built-in rules.

If the agent is too old to apply a configuration, the panel says so. You can still review and approve; it takes effect after the agent is [updated](../agent/updates.md).

### Approve or reject a proposed change

A proposal appears as **Proposed change**, with where it came from (for example "from the AI audit"), when, and why. A table shows each service to **add**, **change** or **remove**.

- **Approve and apply**: the agent picks up the new configuration on its next check-in, about a minute later.
- **Reject**: nothing changes.

Only owners and admins can approve or reject. Others see "An owner or admin can approve it."

Before a configuration reaches the agent, Argus checks every entry against what the agent reported for that server (for example, that an endpoint is a port the service really listens on). The agent checks it again before using it.

### Undo

**Undo the last change** goes back to the previous configuration.

## Setup tasks

Some monitoring needs a one-time change on the server that Argus won't make on its own. For example:

- Creating a read-only database login when the helper couldn't.
- Turning on a status page, such as `pm.status_path` for PHP-FPM.
- Storing existing monitoring credentials in `/etc/obs-agent/credentials/<service>.yaml`.

These appear as **Setup tasks**. Each task has:

- A title and **why** it's needed.
- Numbered **steps** with exact commands for the server's OS.
- Sometimes a **caution**.
- **Argus checks:** the read-only check that confirms it worked.

When you've done it, click **I did this**. Monitoring that waited for the task starts on the agent's next check-in, and the agent checks the endpoint itself before using it. If you don't want to do it, click **Dismiss**.

Configuration entries that wait for a task are stored and shown as **waits for:** but are not sent to the agent until the task is done.

!!! warning
    Setup tasks never ask you to change how a service authenticates its existing clients or to restart it beyond what monitoring needs. If a task asks for something that looks wrong for your server, dismiss it.

## AI audit

The AI audit reads the facts the agent reported about a server and proposes a monitoring configuration and setup tasks. It's on by default in every workspace; an owner can turn it off. It only runs when an owner or admin clicks **Run AI audit**.

### What the AI can and can't do

- It can only **propose** changes to what the Argus agent collects. Nothing is applied until an owner or admin approves.
- It **never changes anything on your server** except, after your approval, the Argus agent's own configuration.
- Anything that would change the server itself becomes a **setup task** for a person.
- Argus checks every suggestion before it reaches your agent.

### What is sent to the AI model provider

When the audit is on, facts about the workspace's servers are sent to the AI model provider: discovered services, ports, package and unit names, config and log file paths. **Never** file contents, log lines or passwords.

Argus does not use your telemetry to train AI models.

### Turn it off (or back on)

1. An **owner** opens **Admin → AI server audit**.
2. Untick (or tick) **Use the AI audit in this workspace**.

When it's off, nothing about your servers is sent to the AI model provider. Admins see whether it's on but can't change it. If the panel says it isn't configured on this server, the AI audit isn't available.

### Run an audit

1. Open a server page and go to **Monitoring setup**.
2. Click **Run AI audit** (owners and admins).
3. Watch **What the AI did** fill in step by step: every lookup the AI makes and every check Argus runs on its answer.
4. Review the **Proposed change** and any **Setup tasks**, then approve or reject.

If nothing has changed on the server since the last audit, Argus reuses the last result without asking the model again ("reused (nothing changed)"). Click **re-check** to ask again anyway.

Only one audit per server runs at a time.

### Daily limit

Each workspace has a daily AI usage limit, counted in tokens and reset at 00:00 UTC. **Admin → AI server audit** shows today's model calls and tokens used, and the limit. When the limit is reached, audits stop until the next day.

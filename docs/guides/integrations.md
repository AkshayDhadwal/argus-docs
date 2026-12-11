# Integrations

Argus detects the services running on your servers and monitors them with no per-service install. If something you run isn't supported, request it.

## How service monitoring works

The agent looks for known services every minute. For each one it finds, Argus turns on what it can:

- **Detection and health**: running or stopped, with an alert when it stops or its unit fails.
- **Logs**: the service's log files.
- **Config changes**: changes to its config files appear on the change ledger (content hashes only, never the content).
- **CPU and memory** of its processes.
- **Service metrics**, where a collector exists: for example connections, queue sizes, cache hits.

Detected services appear under **Installed services** on each server page. See [Servers](servers.md#installed-services).

Some services need a one-time setup before Argus can read their metrics, for example a read-only database login or a local status page. On Linux, the agent's helper does common cases for you (see [How the agent works](../agent/how-it-works.md#the-helper-linux)). For the rest, Argus shows the steps. See [Monitoring setup and AI audit](monitoring-setup-and-ai.md).

## What is detected in your workspace

The top of the **Integrations** page lists the services the agents found in your workspace, per server: **Collecting**, **Needs setup**, **Basic monitoring only**, **Unavailable**, or **Stale** (a server has not reported for 15 minutes). Each shows what is collected, the last sample time and, where setup is needed, the agent's fix steps. The full list of what Argus supports is collapsed below it.

## Supported services

The full, current list is on the **Integrations** page in Argus, with what works on Linux, Windows and macOS. Highlights on Linux:

| Category | Services |
|---|---|
| Web and proxies | Nginx and Apache (including traffic, 4xx/5xx and latency from the access log), HAProxy, Caddy, Squid |
| Databases | PostgreSQL and MySQL/MariaDB (Argus creates a read-only monitoring user), MongoDB |
| Caches | Redis/Valkey, Memcached |
| Containers | Docker (CPU, memory, network and restarts per container), containerd |
| Messaging | RabbitMQ (queue and node metrics once its management API is on), Kafka |
| Runtimes | Node.js, Java, .NET, Python app servers, Ruby on Rails, PHP-FPM |
| DNS, time, network | BIND, Unbound, chrony, systemd-timesyncd, Kea DHCP, Open vSwitch |
| Mail | Postfix, Exim, Dovecot |
| Security and directory | OpenSSH, AppArmor, OpenVPN, WireGuard, SSSD, Winbind, Kerberos, OpenLDAP |
| Storage and files | NFS, Samba, LVM, DRBD, iSCSI, CUPS, FTP servers |
| Virtualization | LXD, libvirt, Multipass, QEMU, NVIDIA GPUs |
| Observability | Prometheus, Alertmanager, Nagios, Grafana, Loki, Telegraf |
| OS | System services (systemd), unattended upgrades, kdump |

For runtimes (Node.js, Java, Python and others), Argus monitors process health, CPU, memory and logs. Application metrics need instrumentation in your app.

**Windows:** Windows service state changes are recorded on the change ledger. Service-specific integrations for Windows (IIS, SQL Server and others) are planned.

**macOS:** there is no macOS agent yet.

!!! note
    Some service charts note that their metric names aren't verified against a live installation yet. An empty chart there may mean a naming gap rather than no activity.

## Request an integration

Running something Argus doesn't recognise?

1. Open **Integrations** and scroll to **Request an integration**. From a server page, **Request an integration** pre-fills the server's OS.
2. Fill in:
    - **Service or package** (required), and its **version**.
    - **Installed with**: apt, yum, Docker, binary, Helm and so on.
    - **Operating system** and **OS version**.
    - **What should Argus monitor?**: metrics, logs, health, alerts.
    - **Anything else?**: the metrics that matter to you, ports, how it's configured. Don't paste passwords.
3. Click **Send request**.

Any member of the workspace can send a request.

### Follow a request

**Your workspace's requests** lists every request with its status. Open one to see its progress and the conversation with the Argus team, and to add details or reply. You get an email when its status changes.

Requests are reviewed by demand. When an integration is released, servers running that service pick it up automatically. An agent update may be needed.

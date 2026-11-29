# How the agent works

What runs on your server, what rights it has, how it connects to Argus, and what happens when the connection drops.

## The parts

| Part | Runs as | What it does |
|---|---|---|
| `obs-agent` | Linux: the `obs-agent` system user. Windows: LocalSystem. | The supervisor. Holds the server's identity, discovers services, applies the configuration from Argus, starts and watches the collector, and handles updates. |
| `obs-collector` | Same as the agent (started by it) | Collects metrics, logs and changes, and sends them to Argus. Built on the OpenTelemetry Collector. |
| `obs-agent-helper` | root (Linux, systemd hosts only) | Gives the agent read-only views of things only root can open. See [The helper](#the-helper-linux). |

Files on Linux:

| Path | Contents |
|---|---|
| `/opt/obs-agent` | Binaries (owned by root) |
| `/var/lib/obs-agent` | Identity (certificate and key), working data and the send buffer |
| `/etc/obs-agent/credentials` | Read-only monitoring logins for local services, if any (readable by root and the agent only) |

Files on Windows: binaries in `C:\Program Files\Argus Agent`; identity, working data and `agent.log` in `C:\ProgramData\obs-agent`.

## Identity and connection

- At install, the agent **enrolls** with the one-time enrollment code and receives a **certificate unique to that server**. The code is used once and not stored.
- Every connection to Argus uses that certificate (mutual TLS). Argus knows which workspace and server data belongs to from the certificate, not from the data itself.
- The agent **only connects outward**, to the agent endpoint on port 17443. Nothing on your server listens for Argus.
- The agent renews its certificate automatically.
- Revoking the agent (in Admin, or with **Stop monitoring** on the server page) stops Argus from accepting anything from it.

## Check-ins and remote configuration

The agent checks in with Argus about once a minute. On each check-in it:

- Reports its health and version.
- Picks up a changed collection policy (extra log files, watched files, metrics interval) or an approved [monitoring configuration](../guides/monitoring-setup-and-ai.md).
- Picks up a restart request or a new agent version chosen by an admin.

The agent checks every configuration itself before using it. A policy can only **add** paths, and only under allowed folders. Paths that look like secrets (for example `/etc/shadow`, SSH keys, `.pem` files, cloud credentials) are refused, and the refusal is shown in Admin. This means even someone with access to your Argus account can't make agents send private keys.

The last applied configuration is saved on disk, so after a restart the agent keeps collecting the same data even if Argus is unreachable.

## When Argus is unreachable

The agent keeps collecting. Data waits in a buffer on disk and is sent once the connection is back. Nothing is lost during short outages.

## Resource use

On systemd hosts the agent runs with hard limits so it can't starve your workload:

- CPU: at most 20% of one core.
- Memory: at most 300 MB.
- Lower CPU and IO priority than your services.

It also runs with systemd hardening: a read-only view of the system, writes only to its own state folder, and no way to gain privileges.

## The helper (Linux)

On systemd hosts the installer also sets up `obs-agent-helper`, a small root service. It exists so that service monitoring works with no setup, without giving the agent itself root rights. It has no network listener; it talks to the agent over local sockets only.

It does these things:

| Feature | What it does | Opt out |
|---|---|---|
| Docker | A read-only view of the Docker API: list containers and read their stats and events. It can't create, start, stop, exec into or pull anything. | |
| HAProxy | Read-only stats from HAProxy's stats socket. It can't drain or disable backends. | |
| Database monitoring users | On PostgreSQL and MySQL/MariaDB, when it can sign in as the local database admin without a password (the distribution default), it creates a read-only user `argus_monitor` with a random password, stored only on your server in `/etc/obs-agent/credentials`. If the admin needs a password, it does nothing and Argus shows manual steps instead. | Install with `--no-db-users`, or create `/etc/obs-agent/credentials/<service>.disabled` |
| nginx status page | Stock nginx has no status page, so the helper adds one file, `/etc/nginx/conf.d/argus-status.conf`, serving status on `127.0.0.1:8098` only. It acts only if nginx includes `conf.d`, no status page exists yet and the port is free. It reloads nginx gracefully and removes the file again if the page doesn't answer. The new file shows up as a change in Argus. | Create `/etc/obs-agent/nginx-status.disabled` |

!!! note
    The database user gets monitoring rights only (PostgreSQL: the `pg_monitor` role; MySQL/MariaDB: `PROCESS`, `REPLICATION CLIENT` and read access to `performance_schema`). It can't read your table data.

On hosts without systemd (OpenRC, SysV, containers) the helper isn't installed automatically, so Docker, HAProxy and database metrics need manual setup there.

## The AI and your server

The optional [AI audit](../guides/monitoring-setup-and-ai.md#ai-audit) never runs anything on your server. It can only propose changes to what the agent collects, and a person must approve them.

## Related

- [What the agent collects](what-is-collected.md)
- [Updates](updates.md)
- [Uninstall](uninstall.md)

# What the agent collects

Exactly what the agent sends to Argus by default, what it never sends, and how admins add more.

## Server details

Host name, a host ID, operating system and version, CPU architecture, and the agent version.

## Metrics

Every 30 seconds by default (admins can choose 15 seconds to 5 minutes per label):

- CPU
- Memory
- Disks and filesystems (read-only images and pseudo filesystems are skipped)
- Network
- Load average
- Paging
- Process counts

Also, every minute:

- The **busiest processes** by CPU and memory: process names only, never command lines.
- On Linux, **pressure** information: how much time tasks waited for CPU, memory or IO.
- **Service metrics** for detected services where a collector exists. See [Integrations](../guides/integrations.md).
- CPU and memory per detected service.

## Logs

=== "Linux"

    - `/var/log/syslog`, `/var/log/messages` and `/var/log/*.log`
    - The systemd journal
    - Log files of detected services (for example nginx access and error logs)

=== "Windows"

    - The **System** and **Application** event logs

Before log lines are stored, Argus masks values that look like credentials, such as passwords in URLs. IP addresses and email addresses are not masked. Logs can contain personal data about the people who use your systems; only install the agent where you're allowed to send those logs.

## Changes

Changes go to the change ledger and show as pins on the health strips.

=== "Linux"

    | Change | Source |
    |---|---|
    | Package installs, upgrades and removals | dpkg/apt (Debian, Ubuntu), dnf or yum (RHEL family), zypper (SUSE), apk (Alpine) |
    | Service starts, stops and restarts | systemd |
    | Watched config files | Fingerprints only (hash, size, permissions, owner, modification time) |
    | Reboots and kernel changes | The kernel |

    Config files watched by default: `/etc/hosts`, `/etc/resolv.conf`, `/etc/fstab`, `/etc/ssh/sshd_config`, `/etc/crontab`, `/etc/nginx/nginx.conf`, `/etc/nginx/conf.d/*.conf`, `/etc/systemd/system/*.service`, plus the config files of detected services.

=== "Windows"

    | Change | Source |
    |---|---|
    | Installed programs | The Windows list of installed programs |
    | Services started, stopped, restarted, created or removed | The service manager |
    | Reboots and Windows updates | Boot time and Windows build number |
    | Watched config files | Fingerprints only |

    Config files watched by default: `C:\Windows\System32\drivers\etc\hosts`, `C:\inetpub\wwwroot\web.config`, `C:\nginx\conf\nginx.conf`.

## Service inventory

Every minute, the detected services with their status, version, package, systemd unit, number of processes, listening ports, and config and log file paths. A few minutes after start, an inventory of packages, services and watched files is sent, which powers **What's different** comparisons between servers with the same label.

## What the agent never sends

- **File contents** of watched config files. Only fingerprints, so Argus can tell that a file changed, not what's in it.
- **Command lines** of processes.
- **Passwords and database credentials.** Monitoring logins stay on the server.
- Files outside the allowed folders listed below, or files that look like secrets.

## Extra log files

Owners and admins can add log files and watched config files per label in **Admin → Agents → Collection policy**:

- **Extra log files**: one path or pattern per line, for example `/var/log/nginx/*.log`.
- **Extra watched config files**: changes appear on the ledger, for example `/etc/myapp/*.conf`.
- **Metrics every**: 15 s, 30 s (default), 1 min, 2 min or 5 min.

A label's policy applies to its servers. **All agents** applies wherever a label has no policy of its own. Paths are added to the agent's defaults. Agents pick up changes within about a minute. Each policy shows how many agents applied it.

Allowed folders:

| | Extra log files | Extra watched files |
|---|---|---|
| Linux | `/var/log`, `/opt`, `/srv`, `/home`, `/var/www`, `/var/lib/docker/containers` | `/etc`, `/opt`, `/srv`, `/home`, `/var/www`, `/usr/local/etc` |
| Windows | `C:\ProgramData`, `C:\inetpub\logs`, `C:\Windows\Logs`, `C:\Windows\System32\LogFiles` | `C:\ProgramData`, `C:\inetpub`, `C:\Windows\System32\drivers\etc` |

Paths containing `..`, and paths that look like secrets (for example shadow files, `.ssh`, keys, `.pem`, tokens, credentials, `.aws`, `.kube`), are refused. If an agent refuses a policy, Admin shows **Refused by an agent** with the reason, and nothing in that save is applied.

!!! note
    The agent reads logs as the `obs-agent` user. On Linux it's in the `adm` and `systemd-journal` groups where they exist. A log file that user can't read won't be collected.

## Daily limits

Each workspace has daily limits on log lines and metric points. Change events are always kept. See [Limits and retention](../reference/limits-and-retention.md).

# Supported platforms

Which operating systems and CPU types the Argus agent runs on, and what works on each.

## Linux

| CPU | Platform in Add a server | Typical machines |
|---|---|---|
| x86_64 | **Linux · x86_64** | Most servers and cloud VMs |
| arm64 | **Linux · arm64** | AWS Graviton, Ampere, Raspberry Pi (64-bit) |

The installer is tested on:

- Ubuntu 24.04
- Debian 12
- Rocky Linux 9
- AlmaLinux 10
- Amazon Linux 2023
- openSUSE Leap 15.6
- Alpine 3.22

Other distributions in the Ubuntu, Debian, RHEL and Amazon Linux families are expected to work. The installer is plain POSIX `sh` and needs no package manager. It needs `curl`, `tar`, and either `useradd` or `adduser`.

### Init systems

| Init system | Support |
|---|---|
| systemd | Full: service with resource limits and hardening, plus the helper (Docker, HAProxy and database monitoring with no setup). |
| OpenRC (for example Alpine) | Agent runs as a service. No helper. |
| SysV init | Agent runs as a service. No helper. |
| None (containers, minimal hosts) | Files are installed; you start the agent yourself. The installer prints the commands. |

### What works on Linux

Everything in these docs: metrics, logs (files and the systemd journal), changes (packages, services, config files, reboots, kernel), service discovery and integrations, busiest processes, pressure signals, security findings, and the monitoring setup panel.

## Windows

| Version | Platform in Add a server |
|---|---|
| Windows Server 2019 and newer (64-bit) | **Windows Server** |

The installer also accepts Windows 10 and 11 (64-bit) and needs Windows PowerShell 5.1 or later. It uses the `curl.exe` and `tar` built into Windows.

### What works on Windows

- Metrics: CPU, memory, disks, network, paging, processes.
- Logs: the System and Application event logs.
- Changes: installed programs, services (start, stop, restart, created, removed), reboots and Windows updates, watched config files.
- Service state and the **Service stopped** alert (agent 0.12.3 or newer): IIS (W3SVC), SQL Server and SQL Server Agent (default and named instances), DNS Server, DHCP Server, Active Directory (NTDS), Remote Desktop and WinRM are listed under **Services** on the server page, running or stopped, and an alert opens when one that was running stops. To watch any other service, set `ARGUS_WATCH_SERVICES` for the agent: comma-separated service names, a trailing `*` matches a prefix (for example `Spooler,MyApp,Contoso*`).
- Incidents, alerts, forecasts and capacity.

Not yet on Windows:

- Service-specific metrics for IIS, SQL Server and others (only their state, and the alert when they stop, are covered; metrics are planned).
- Security findings (they read Linux cron, sudo, SSH and account logs).
- The helper.

## macOS

There is no macOS agent yet.

## Containers and Kubernetes

**Kubernetes.** Argus has a Kubernetes agent: a DaemonSet that puts one agent on every Linux node, installed with Helm or one `kubectl apply` from **Kubernetes** in the dashboard. It reports each node as a server and adds the cluster view: pods, workloads, Services, Ingresses, volumes, events and deploys, with problems ranked by what changed before them. Nodes running Windows, and Fargate or other virtual nodes, have no agent; the cluster page lists them as not covered.

- Tested with Kubernetes 1.32 (kind) and k3s. The agent uses only the stable Kubernetes API (RBAC read access) and the kubelet's stats endpoint.
- The pods need two public images (`curlimages/curl` and `gcr.io/distroless/static-debian12`, pinned by digest); behind a registry allow-list, mirror them and set `fetchImage` and `runtimeImage` in the Helm chart.
- Pod Security: the `argus` namespace is labelled `privileged` (host network and read-only host paths).

On a host with no init system the installer puts the files in place and prints how to start the agent. Docker containers on a monitored Linux host are covered by the Docker integration.

## Mobile

The Argus app is for Android (Android 9 or newer).

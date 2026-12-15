# Add a server

Install the Argus agent on a Linux or Windows server with one command, and confirm it's reporting.

<figure class="argus-video"><video controls preload="none" poster="../../videos/add-linux-server.jpg" src="../../videos/add-linux-server.mp4"></video><figcaption>Adding a Linux server, from install command to first data</figcaption></figure>

## Before you start

- **Role:** only owners and admins can add servers. Adding a server creates a credential that can join servers to your workspace. Other roles see "Admins add servers".
- **Server limit:** during the preview a workspace can connect up to 5 servers. See [Limits and retention](../reference/limits-and-retention.md).
- **Access on the server:**
    - Linux: a user who can use `sudo`, plus `curl` and `tar`.
    - Windows: PowerShell opened with **Run as administrator**.
- **Network:** the server needs outbound access only. Nothing on your server listens for Argus.

| Direction | Destination | Port | Used for |
|---|---|---|---|
| Outbound | `onebyphantom.com` | TCP 443 (HTTPS) | Downloading the agent bundle |
| Outbound | The agent endpoint shown in your install command | TCP 17443 | Enrolling, and sending metrics, logs and changes |

No inbound ports need to be opened. If your firewall or cloud security group restricts outbound traffic, allow both destinations.

The agent endpoint is `agent.onebyphantom.com` for installs made from 15 December 2026. Servers installed earlier keep reporting to `agent.instagrowapp.com`, which still works with the same certificate. If you allowlist by name, allow both for now; the old name will not be removed without notice.

Supported systems are listed in [Supported platforms](../reference/supported-platforms.md).

## Step 1: Choose

In Argus, open **Servers** and click **Add a server** (you also land here right after signing up).

1. **Label.** Groups servers in the fleet ledger and in filters, for example `web`, `workers` or `db`. Letters, digits, dot, dash and underscore. The default is `servers`. Give servers that do the same job the same label: Argus compares them with each other (see [Servers](../guides/servers.md#whats-different)).
2. **Platform.** Linux x86_64, Linux arm64, or Windows Server.
3. **How many servers?**

| Option | Uses | Valid for | Good for |
|---|---|---|---|
| **One** | 1 server | 1 hour | Installing by hand on one server |
| **Several** | Up to 25 servers | 24 hours | Scripts, images and automation |

If your workspace has fewer free server slots than the option allows, the command works for the number of slots left.

Click **Create install command**.

## Step 2: Run the command on the server

Argus shows one command. Copy it with the **Copy** button. The command contains an enrollment code (it starts with `obs_enr_`).

!!! warning "Treat the command like a password"
    The command is shown only once. Anyone who has it can join a server to your workspace until it expires or is used up. Don't paste it into tickets or chat.

The command looks like this (your page fills in the real values):

=== "Linux"

    Run as a user who can use sudo:

    ```bash
    curl -fsSL -H "Authorization: Bearer obs_enr_..." https://onebyphantom.com/downloads/argus-agent-linux-amd64.tar.gz | tar -xz && cd argus-agent && \
      sudo OBS_ENROLL_TOKEN=obs_enr_... sh install.sh --server https://<agent endpoint>:17443 --ca-file root.crt
    ```

=== "Windows"

    Run in PowerShell opened with **Run as administrator**:

    ```powershell
    curl.exe -fsSL -H "Authorization: Bearer obs_enr_..." https://onebyphantom.com/downloads/argus-agent-windows-amd64.tar.gz -o argus-agent.tar.gz; tar -xzf argus-agent.tar.gz; cd argus-agent
    $env:OBS_ENROLL_TOKEN='obs_enr_...'; powershell -ExecutionPolicy Bypass -File .\install.ps1 -Server https://<agent endpoint>:17443 -CaFile root.crt
    ```

### What the installer does

=== "Linux"

    1. Downloads the agent bundle from your workspace. The enrollment code authorises the download.
    2. Unpacks `argus-agent/`: the agent, the collector, the installer and your workspace's CA certificate.
    3. Checks that the bundle runs on this CPU. If you picked the wrong platform, it tells you to pick x86_64 or arm64 instead.
    4. Creates a system user `obs-agent` (no login shell) and adds it to the `adm` and `systemd-journal` groups where they exist, so it can read logs.
    5. Installs the binaries in `/opt/obs-agent` and keeps its state in `/var/lib/obs-agent`.
    6. Enrolls: the server gets a certificate unique to it.
    7. Installs and starts the `obs-agent` service. It runs as the `obs-agent` user, not root.
    8. On systemd hosts, also installs a small root helper, `obs-agent-helper`. It gives the agent read-only views of Docker and HAProxy, and creates read-only database monitoring users. See [How the agent works](../agent/how-it-works.md#the-helper-linux).

    The installer works with systemd, OpenRC and SysV init. On a host with no init system (for example a container) it installs the files and prints how to start the agent by hand.

    To skip creating database monitoring users, add `--no-db-users` after `sh install.sh`.

=== "Windows"

    1. Downloads and unpacks the agent bundle, as on Linux.
    2. Copies the agent to `C:\Program Files\Argus Agent`. State and the agent log live in `C:\ProgramData\obs-agent`.
    3. Enrolls with a certificate unique to this server, then removes the enrollment code from the PowerShell session.
    4. Installs the `obs-agent` Windows service. It starts automatically (delayed start) and restarts on failure.

    Windows servers send metrics, the System and Application event logs, and changes: installed programs, services, reboots and Windows updates.

The enrollment code is passed in an environment variable, so it stays out of your shell history and process lists.

## Step 3: Wait for the server

The page watches the new agent and ticks three checks:

1. **Agent enrolled**: the install command ran and the agent got its certificate.
2. **Server identified**: the agent's first report arrived.
3. **Sending data**: metrics, logs and changes are arriving.

When all three are green, click **Open the server**. This usually takes a minute or two.

With a **Several** command, the page keeps counting servers as they enroll.

### If it takes longer than 3 minutes

The page shows hints. In short:

- Read the command's output on the server for an error.
- Check outbound access from the server:

    === "Linux"

        ```bash
        curl -sv https://onebyphantom.com/login -o /dev/null
        journalctl -u obs-agent -n 50
        ```

    === "Windows"

        ```powershell
        Test-NetConnection onebyphantom.com -Port 443
        Get-Content C:\ProgramData\obs-agent\agent.log -Tail 50
        ```

- An expired or used command can't enroll. Go back to **Add a server** and create a new one.

More fixes in [Troubleshooting](../agent/troubleshooting.md).

## Verify the server is connected

Any time later:

- **Servers** lists the server with a status. **Last data** shows when it last reported.
- The server page shows **reporting** next to its name. A server counts as offline when nothing has arrived for 5 minutes.
- **Admin → Agents** shows each agent's status, version, label, last seen time and certificate expiry.

## Enrollment tokens in Admin

The **Add a server** page is the easy way. Owners and admins can also manage enrollment tokens in **Admin → Agents → Enrollment tokens**:

- Create a token with your own lifetime (1 to 720 hours), number of uses (1 to 1000) and label.
- See active tokens with uses left, expiry and who created them.
- **Delete** a token you no longer need. Servers that already enrolled with it are not affected.

## Next step

[Your first hour with Argus](first-hour.md): what appears when, and where to look.

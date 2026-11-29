# Troubleshooting

Fixes for the most common agent problems: install errors, a server that doesn't appear, missing data and missing alerts.

## Useful commands

=== "Linux"

    ```bash
    systemctl status obs-agent             # is it running?
    journalctl -u obs-agent -n 50          # the agent's recent log
    sudo /opt/obs-agent/obs-agent version  # installed version
    sudo /opt/obs-agent/obs-agent whoami   # can it reach Argus with its certificate?
    ```

    On OpenRC or SysV hosts the log is `/var/log/obs-agent.log`.

=== "Windows"

    ```powershell
    Get-Service obs-agent
    Get-Content C:\ProgramData\obs-agent\agent.log -Tail 50
    & "C:\Program Files\Argus Agent\obs-agent.exe" version
    & "C:\Program Files\Argus Agent\obs-agent.exe" whoami
    ```

`whoami` connects to Argus with the server's certificate and prints who Argus thinks it is. If it works, identity and network are fine.

## Install errors

| Message | Cause and fix |
|---|---|
| `enrollment token invalid or expired` | The command was already used, expired (1 hour for **One**, 24 hours for **Several**) or was deleted. Create a new one in **Add a server**. |
| `a valid enrollment token is required` (during download) | Same as above: the download is authorised by the same code. |
| `this bundle doesn't run on this machine` | You picked the wrong CPU type. Choose Linux x86_64 or arm64 to match `uname -m`. |
| `must run as root` | Run the command with `sudo` as shown. |
| `cannot create user: neither useradd nor adduser found` | Install shadow-utils, for example `dnf install -y shadow-utils`, then run the command again (create a new one if it expired). |
| `run this in a PowerShell opened with "Run as administrator"` | Windows: open PowerShell as administrator. |
| `this bundle needs 64-bit Windows` | Only 64-bit Windows is supported. |
| `Self-service workspaces can connect up to 5 servers during the preview` | Your workspace is full. Remove a server, or contact support. |
| `too many enrollment attempts; try again in a minute` | Wait a minute and retry. |

## The server doesn't appear

1. **Check the command's output** for an error (table above).
2. **Check outbound network access.** The server needs outbound HTTPS to `onebyphantom.com` and outbound TCP 17443 to the agent endpoint shown in your install command.

    === "Linux"

        ```bash
        curl -sv https://onebyphantom.com/login -o /dev/null
        nc -vz <agent endpoint host> 17443
        ```

    === "Windows"

        ```powershell
        Test-NetConnection onebyphantom.com -Port 443
        Test-NetConnection <agent endpoint host> -Port 17443
        ```

    If port 17443 is blocked, allow outbound TCP 17443 in your firewall or cloud security group.

3. **Check the agent is running** and read its log (commands above).
4. Check [status.onebyphantom.com](https://status.onebyphantom.com) for **Agent connections**.

## The server shows offline or "not reporting"

A server is offline when nothing has arrived for 5 minutes.

- Is the server up? Is the `obs-agent` service running?
- Did outbound access to port 17443 change (firewall, proxy, security group)?
- Was the agent revoked? **Admin → Agents** shows its status.
- Open the **Host silent** incident: **Why it's silent** gives Argus's best explanation, for example that many servers stopped at once (a shared problem) or that the agent still checks in but data doesn't arrive.

The agent buffers data on disk while it can't reach Argus and sends it when the connection is back.

## Charts are empty but the server is reporting

- If a banner says **The metrics store is unreachable**, it's on the Argus side. Changes, incidents and alerts still work. Check the status page.
- If **Admin → Usage today** shows metric points being dropped, your workspace hit its daily limit. Data resumes at 00:00 UTC. See [Limits and retention](../reference/limits-and-retention.md).

## Logs are missing

- The default sources are listed in [What the agent collects](what-is-collected.md#logs). Add others in **Admin → Agents → Collection policy**.
- The agent reads logs as the `obs-agent` user. A file that user can't read won't be collected. On Linux it's in the `adm` and `systemd-journal` groups where they exist.
- A policy path outside the allowed folders, or one that looks like a secret, is refused. Admin shows **Refused by an agent** with the reason, and the policy shows **failed**.
- New log files are read from the end: lines written before collection started aren't sent.
- If **Usage today** shows log lines being dropped, the daily limit was reached.

## A service shows "needs setup" or no service metrics

Open the service's page and look at **What Argus monitors**. Every unchecked item has **How to fix** steps. See [Monitoring setup and AI audit](../guides/monitoring-setup-and-ai.md).

Common causes:

- The database admin needs a password, so the helper couldn't create the monitoring user. Follow the setup task.
- The host doesn't use systemd, so the helper isn't installed.
- A config file is in a folder the agent can't read (for example Redis keeps `/etc/redis` private), so config changes aren't tracked.

## A policy shows "failed"

In **Admin → Agents**, hover **failed** to see the reason. The agent keeps its previous settings until you fix the policy.

## An update failed

The agent rolled back to the last working version by itself. **Admin → Agents** shows it as **unhealthy** with the reason. See [Updates](updates.md#automatic-rollback).

## I'm not getting incident emails

- Is your email address **confirmed**? (Account page.)
- Is **Incident alerts** ticked?
- Look in the spam folder.
- Does the account page say **Email ... is paused**? See [Notifications](../guides/notifications.md#if-email-stops-arriving).
- Ask an admin to send a test email from **Admin → Users**.

## Still stuck?

Contact support from the **Support** link in Argus, topic "Help setting up or using Argus". Include the server's OS, the agent version, and the last lines of the agent log. Don't paste enrollment codes or deploy keys.

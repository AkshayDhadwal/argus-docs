# Uninstall the agent

Stop monitoring a server in Argus, then remove the agent and everything it added from the server.

## 1. Stop monitoring in Argus first

On the server's page in Argus, scroll to the bottom and click **Stop monitoring this server** (owners and admins). This revokes the agent's certificate and closes the server's open incidents.

If you uninstall first, the server just goes quiet and the **Host silent** alert fires.

After 2 minutes you can also **Remove this server** from the fleet. Its change history stays. See [Servers](../guides/servers.md#stop-monitoring-or-remove-a-server).

## 2. Remove the agent from the server

=== "Linux"

    From the folder where you ran the install command:

    ```bash
    sudo sh argus-agent/install.sh --uninstall
    ```

    This stops and removes the `obs-agent` and `obs-agent-helper` services, and deletes `/opt/obs-agent`, `/var/lib/obs-agent` (including the server's identity) and `/run/obs-agent`.

    It keeps:

    - The `obs-agent` system user. Delete it with `sudo userdel obs-agent` if you want.
    - `/etc/obs-agent/credentials`, if it exists (see below).

=== "Windows"

    In PowerShell opened with **Run as administrator**:

    ```powershell
    powershell -ExecutionPolicy Bypass -File "C:\Program Files\Argus Agent\install.ps1" -Uninstall
    ```

    This stops and removes the `obs-agent` service, and deletes `C:\Program Files\Argus Agent` and `C:\ProgramData\obs-agent` (including the server's identity).

### Linux: no longer have the install folder?

Remove the same things by hand:

```bash
sudo systemctl disable --now obs-agent obs-agent-helper
sudo rm -f /etc/systemd/system/obs-agent.service /etc/systemd/system/obs-agent-helper.service
sudo systemctl daemon-reload
sudo rm -rf /opt/obs-agent /var/lib/obs-agent /run/obs-agent
```

On OpenRC or SysV hosts, stop the service and remove `/etc/init.d/obs-agent` instead of the systemd units. The log there is `/var/log/obs-agent.log`.

## 3. Clean up what the helper added (Linux)

The uninstaller doesn't undo these. Check whether they exist on your server.

**Database monitoring users.** If the helper created a read-only `argus_monitor` user, drop it and delete the credentials folder:

```bash
# PostgreSQL
sudo -u postgres psql -c 'DROP ROLE IF EXISTS argus_monitor;'
# MySQL / MariaDB
sudo mysql -e "DROP USER IF EXISTS 'argus_monitor'@'localhost', 'argus_monitor'@'127.0.0.1';"
sudo rm -rf /etc/obs-agent
```

**nginx status page.** If `/etc/nginx/conf.d/argus-status.conf` exists, remove it and reload nginx:

```bash
sudo rm -f /etc/nginx/conf.d/argus-status.conf
sudo nginx -t && sudo systemctl reload nginx
```

## Reinstalling later

Create a new install command in **Add a server** and run it. The server joins with a new identity.

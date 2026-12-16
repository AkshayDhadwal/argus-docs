# Security and privacy

How Argus protects your account, your servers and your data, what it collects, and the controls you have.

The legal versions are the [Privacy Policy](https://onebyphantom.com/privacy) and the [Terms of Service](https://onebyphantom.com/terms). This page summarises them and the product behaviour behind them.

## The short version

- Argus collects what it needs to work: your account details, and the metrics, logs and changes your servers send.
- No advertising, no tracking cookies, no third-party analytics. Your data is never sold.
- Your telemetry is not used to train AI models.
- You can download your data or delete your account and workspace from your account page at any time.

## Your servers

- **Outbound only.** The agent connects out to Argus. Nothing on your server listens for Argus, and no inbound port is opened.
- **One identity per server.** Each server enrolls with a one-time enrollment code and gets its own certificate. Every connection uses TLS with that certificate. Revoking a server (Stop monitoring, or revoke in Admin) cuts it off within about a minute.
- **Least privilege on Linux.** The agent runs as its own `obs-agent` user, not root, with CPU and memory caps and a read-only view of the system. A small root helper gives it read-only views of Docker and HAProxy and creates read-only database monitoring users. See [How the agent works](agent/how-it-works.md).
- **The agent decides what it reads.** Admins can add log files and watched files only under known directories, and the agent refuses paths that look like secrets (keys, `.pem` files, `.ssh`, `/etc/shadow`, credentials). A compromised Argus account can't make agents send your private keys.
- **Config files are fingerprinted, never read into Argus.** For watched files, Argus records a hash, size, owner and modification time, never the contents.
- **Database passwords stay on the server.** Monitoring logins live in `/etc/obs-agent/credentials/` on the server and never travel to Argus.
- **Signed updates.** The agent only updates when an admin chooses a version, and only to a release signed by Argus. A release that doesn't stay healthy is rolled back. See [Agent updates](agent/updates.md).
- **AI proposes, people approve.** The AI audit (on by default; an owner can turn it off) can only propose changes to what the agent collects. An owner or admin approves every change, and Argus checks every suggestion before it reaches your agent. See [Monitoring setup and AI audit](guides/monitoring-setup-and-ai.md).

## Your account

- Passwords are stored only as bcrypt hashes. Minimum 12 characters.
- Sign-in is rate-limited: after 5 failed attempts it pauses for a minute.
- Two-factor sign-in with an authenticator app, with one-time recovery codes. See [Sign up](getting-started/sign-up.md#turn-on-two-factor-sign-in).
- Sign in with Google uses Google's standard sign-in; Argus receives your Google account ID, name and confirmed email address, nothing else.
- Browser sessions last up to 12 hours. Changing or resetting your password signs out your other browsers.
- In the Android app, acknowledging, snoozing or resolving an incident needs your fingerprint or PIN.
- Every important action in a workspace is recorded in the [audit log](guides/team-and-roles.md#audit-log).

## What Argus collects

| Data | What exactly |
|---|---|
| Account | Email address, password hash, workspace name, role, email preferences, sign-up and last sign-in time. With Google sign-in: your Google account ID, name and confirmed email. |
| Sessions and security | For each signed-in browser or phone: IP address, browser or app name, start and expiry time. The workspace audit log. |
| Phone app | Device name, app version and a push token. |
| Server telemetry | Host name, host ID, OS and architecture; CPU, memory, disk, network and load metrics; log lines; change events. See [What the agent collects](agent/what-is-collected.md). |
| Product events | First-party records such as "account created" or "first server connected", without IP address or browser details. |
| Support messages | Your email address and what you write. |
| Email delivery | Which alert went to which address and whether delivery succeeded. |

Before log lines are stored, Argus masks values that look like credentials, such as passwords in URLs. IP addresses and email addresses in logs are not masked.

!!! warning "Logs can contain personal data"
    Web server logs, for example, may contain your users' IP addresses or user names. You choose which servers run the agent and which logs it reads. Don't point the agent at logs you're not allowed to share.

### Cookies

One cookie keeps you signed in. Your theme choice is stored in your browser. That's all.

## Where data is stored

| What | Where |
|---|---|
| Argus servers and databases | A server in Germany |
| Encrypted backups | Amazon Web Services, Frankfurt, Germany |
| Email | Amazon Simple Email Service (Mumbai, India region) |
| Phone push | Google Firebase Cloud Messaging delivers a wake-up signal only. The app fetches incident details directly from Argus. |

## How long data is kept

| Data | Kept for |
|---|---|
| Metrics | 90 days |
| Log lines | 15 days |
| Account, changes, incidents, audit log | While your account or workspace exists |
| Sessions | Until you sign out or the session expires |
| Encrypted backups (disaster recovery only) | Daily backups 35 days; monthly backups 365 days |

## Your controls

- **Download** your data as JSON from your account page. See [Account and workspace](guides/account-and-workspace.md#download-your-data).
- **Delete** your account (and, if you're the only owner, the workspace) from your account page. Database records are deleted immediately, metrics and logs within minutes. Backup copies expire on the schedule above.
- **Unsubscribe** from product email at any time.
- **Ask** about your data through [support](https://onebyphantom.com/support), topic "Privacy or my data". Requests are answered within 30 days.

## Report a security issue

Use the [support form](https://onebyphantom.com/support) with the topic **Report a security issue**. Good-faith reports are welcome. Researchers who act responsibly and don't access other people's data won't face action.

## Keeping your telemetry in your own stores

By default Argus stores your workspace's metrics, logs and traces. If your data may not leave your own account or region, a workspace owner can choose **Admin → Where your data is stored** and point the workspace at **VictoriaMetrics**, **VictoriaLogs** and optionally **VictoriaTraces** that you run.

- The stores must be reachable over **https** from the internet and protected by a bearer token or a user name and password that your reverse proxy checks. Argus refuses private and internal addresses.
- Argus tests reading and writing on every store with your credentials before saving anything, and keeps the credentials encrypted.
- From then on the workspace's new telemetry is written to your stores and read back from them. Argus does not store it. You set region, encryption and retention on your own stores.
- Argus still holds your accounts and sign-in, alert rules and incidents, the list of your servers, applications and clusters, recorded changes, the audit log and usage counts. The page lists this and shows how much telemetry Argus's own stores still hold for the workspace (data sent before you switched is not copied; there is a button to delete it).
- Without a trace store of your own, application traces are off for that workspace.

Writing directly to object storage (S3, Google Cloud Storage, Azure Blob) with lifecycle rules managed in Argus is not available.

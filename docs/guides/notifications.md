# Notifications

How Argus tells you about incidents: email, and push to the Argus Android app.

## What triggers a notification

| Event | When |
|---|---|
| **Opened** | A new incident opens. |
| **Still open** | Nobody has acknowledged the incident. Sent every 5 minutes, up to 3 times. |
| **Escalated** | A more severe alert joined the incident, so its severity went up. Held back while the incident is snoozed. |
| **Resolved** | The incident is resolved. |

Acknowledging, snoozing or resolving an incident stops the "still open" reminders. See [Incidents and alerts](incidents-and-alerts.md#acknowledge-snooze-and-resolve).

Every member of the workspace who has turned on a channel gets the notification. There is no per-person schedule or routing yet.

## Email

### Turn incident emails on or off

1. Confirm your email address. Unconfirmed addresses get no incident email.
2. Open your [account page](https://onebyphantom.com/account).
3. Under **What we email you**, tick **Incident alerts** and click **Save preferences**.

Owners and admins can also switch email alerts on or off for each member in **Admin → Users → Email alerts**.

### What an incident email contains

- The subject names the event, the severity, the incident and the server, for example `[Argus] Opened · high: <incident title> on web-1`.
- The body lists the changes made on the server before the incident, most recent first, or says that no changes were recorded in the last 2 hours.
- A link opens the incident in Argus.

Emails about the same incident thread together in most mail clients.

### Test email

In **Admin → Users**, click **Send me a test email**. It goes to your own address. Check the inbox and the spam folder after a minute.

### If email stops arriving

If your mail server rejects a message from Argus, or someone marks one as spam, Argus stops sending to that address to protect delivery. Your account page then shows **Email to ... is paused**. Fix the mailbox (or mark Argus as "not spam"), then ask support to resume.

### Other email

Separate from incident alerts, Argus can send a **weekly summary and setup tips**: a Monday recap of changes and incidents, and at most one reminder while you're getting set up. Turn it off on your account page or with the one-click unsubscribe link in each message. Turning it off doesn't affect incident alerts.

Owners and admins also get an email when the workspace reaches 80% and 100% of a daily data limit. See [Limits and retention](../reference/limits-and-retention.md).

## Chat and on-call channels

Owners and admins can send incidents to the places the team already works. Open **Admin**, then **Notifications**, then **Add a channel**.

| Channel | What you paste | What Argus sends |
|---|---|---|
| Slack | An incoming webhook address (`hooks.slack.com`) | A message per incident event, with what changed before and a link |
| Microsoft Teams | The address of a Workflows webhook | An adaptive card with an **Open incident** button |
| Discord | A webhook address | A message; mentions are switched off |
| Google Chat | A space webhook address | A message |
| PagerDuty | An Events API v2 integration key | A trigger when an incident opens or gets worse, a resolve when it closes (one PagerDuty incident per Argus incident) |
| Opsgenie | The region (us or eu) and an API integration key | An alert with priority P1 to P5, closed when the incident resolves |
| Webhook | An `https` address and a signing secret | The incident as JSON, signed |

Each channel has a name, a **severity floor** (every incident, warning and above, high and critical, or critical only) and an on/off switch. **Send test** posts a sample incident and tells you whether the service accepted it. The list under it shows the last deliveries, with the reason when one failed. A failed delivery is retried three more times.

Addresses and keys are stored encrypted and are never shown again after you save them; to change one, remove the channel and add it again. Argus refuses addresses that are not on the service's own domain (for the chat services) and addresses on private or local networks (for webhooks), and it does not follow redirects. A workspace can have 20 channels.

### Verify a webhook

Every webhook request has three headers: `X-Argus-Timestamp` (seconds since 1970), `X-Argus-Event` (`opened`, `escalated`, `updated` or `resolved`) and `X-Argus-Signature`, which is `sha256=` followed by the hex HMAC-SHA256 of `<timestamp>.<raw body>` with your signing secret. Recompute it from the raw body, compare in constant time, and reject a timestamp older than a few minutes.

```python
import hmac, hashlib, time
def valid(secret: bytes, timestamp: str, body: bytes, header: str) -> bool:
    expected = "sha256=" + hmac.new(secret, timestamp.encode() + b"." + body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, header) and abs(time.time() - int(timestamp)) < 300
```

The body has `type`, `incident_id`, `tenant_id`, `title`, `severity`, `entity`, `evidence` (what changed before), `at` and `url`.

Channels are for incidents only; a message that nobody reads does not wake anyone, so keep **Send** at **high and critical** for an on-call tool such as PagerDuty.

## Mobile push (Android)

The Argus Android app is an on-call companion. It gets a push for the same incidents as email, and lets you act on them.

### Sign in on the app

1. Open the app. It connects to Argus cloud by default.
2. Enter your work email and password. If two-factor sign-in is on, enter the code from your authenticator app (or a recovery code).

The app signs in with a password. If you signed up with Google, first set a password on your [account page](account-and-workspace.md) (within 15 minutes of signing in with Google).

Your phone becomes a registered device. Signing in on the app also completes the **Get alerted** step of the Getting started checklist.

### What the app does

- **Incidents**: open and all incidents, with what changed before them, likely causes and the timeline.
- **Acknowledge**, **Snooze** and **Resolve**. The app asks for your fingerprint or PIN first, and confirms the incident by name. Each action is recorded in the audit log with your name and the device.
- **Fleet**, **Servers**, services and **Deploys**.
- **Send test push** in settings, to check that your phone gets woken for incidents.

### How push works

A push only wakes the app. It carries the incident ID and severity, never incident details. The app then fetches the incident from Argus over your signed-in connection. Argus's incident list is the source of truth, so a missed push never loses an incident: it's still in the list.

### Stop push to a phone

Sign out in the app. This unregisters the device. Lost the phone? An owner or admin can revoke it in **Admin → Phones**. When an admin removes you from a workspace, your phones stop receiving pages for it.

## Checklist: make sure you'll hear about incidents

- [ ] Email address confirmed (account page shows **confirmed**).
- [ ] **Incident alerts** ticked on the account page.
- [ ] Test email received (Admin → Users).
- [ ] Optional: Android app signed in, and **Send test push** works.
- [ ] Argus mail is not going to spam.

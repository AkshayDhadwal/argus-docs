# Notifications

How Argus tells you about incidents: email, push to the Argus Android app, and chat and paging tools such as Slack, Microsoft Teams, PagerDuty and Opsgenie.

## What triggers a notification

| Event | When |
|---|---|
| **Opened** | A new incident opens. |
| **Still open** | Nobody has acknowledged the incident. Sent every 5 minutes, up to 3 times. |
| **Escalated** | A more severe alert joined the incident, so its severity went up. Held back while the incident is snoozed. |
| **Resolved** | The incident is resolved. |

Acknowledging, snoozing or resolving an incident stops the "still open" reminders. See [Incidents and alerts](incidents-and-alerts.md#acknowledge-snooze-and-resolve).

Every member of the workspace who has turned on a channel gets the notification. There is no per-person schedule or routing yet.

## Chat and paging channels

Owners and admins add destinations under **Admin → Notifications**. Each one gets the incidents at or above the severity you choose.

| Destination | How you connect it |
|---|---|
| **Slack** | Click **Add to Slack** and approve. Buttons, threads and `@Argus` chat. See [Slack](slack.md). |
| **Slack (incoming webhook)** | Paste a webhook address from Slack. Plain messages only. |
| **Microsoft Teams** | The address of a Workflows webhook. |
| **Discord** | Click **Add to Discord** and approve the bot. Buttons, threads and routing rules. See [Discord](discord.md). Or paste a channel webhook address for plain messages. |
| **Google Chat** | A space webhook address. |
| **PagerDuty** | The integration (routing) key of an Events API v2 integration. Incidents trigger and resolve one alert each. |
| **Opsgenie** | The region and an API integration key. Incidents create and close one alert each. |
| **Webhook (signed)** | Your own endpoint. Each request carries an `X-Argus-Signature` you verify. See [API](api.md#outgoing-webhooks). |

**Need a tool that is not listed?** Use **Request an integration** at the bottom of the chat apps section (or [contact support](https://app.onebyphantom.com/support?topic=integration)) and tell us which one. Anything that can receive an HTTPS request already works through **Webhook (signed)**.

Addresses and keys are stored encrypted and are never shown again. **Send test** on a channel sends a sample incident and tells you straight away whether the other side accepted it.

### Discord (messages only)

For buttons, threads and routing rules, use the [Discord bot](discord.md). For plain messages in one channel, click **Connect a channel** (Admin → Notifications). Discord asks which server and channel Argus may post to; approve, and you come back to Argus with a new channel called "Discord channel …" and a short message in Discord saying it is connected. It gets incidents at **warning** and above; rename it or change that in the table, the same as any other channel. To post to another channel, click **Connect Discord** again.

Argus asks Discord for one thing only: an incoming webhook for the channel you pick. It does not join your server as a bot and cannot read messages. **Removing** the channel in Argus also deletes that webhook in Discord. A channel you made by pasting a webhook address yourself is left alone when you remove it. You can also revoke Argus any time in Discord under the channel's **Integrations**.

If you do not see **Connect Discord**, the operator of your Argus server has not set Discord up yet; you can still paste a webhook address.

### PagerDuty two-way sync

Argus opens and resolves a PagerDuty alert for each incident. With two-way sync on, it also listens to PagerDuty: when someone **acknowledges** or **resolves** the alert there, the Argus incident is acknowledged or resolved too, and the Slack and Discord messages follow. The timeline and audit log say it was done **via PagerDuty**, and name the person.

Turn it on from the PagerDuty channel's row in **Admin → Notifications**, with **Two-way sync**:

1. Click **Make the webhook address** and copy it. It is shown once; a new address replaces the old one.
2. In PagerDuty open **Integrations → Generic Webhooks (v3) → New Webhook**. Paste the address, choose the scope (the account or one service), tick **incident.acknowledged** and **incident.resolved**, and save.
3. PagerDuty shows a **signing secret** for the webhook. Paste it into Argus and click **Save**. With a secret stored, Argus ignores any request that is not signed by PagerDuty.
4. In PagerDuty choose **Send test event**. The panel shows when it arrives.

Only alerts Argus opened are acted on; alerts from other tools, and alerts of another workspace, are ignored. A repeat does nothing, and Argus resolving an incident does not loop back. The person named is the one PagerDuty reports; they are shown as, for example, "Jane Doe (PagerDuty)", not matched to an Argus account.

### Which incidents a channel gets

- **Send** sets the lowest severity: every incident, warning and above, high and critical, or critical only.
- **Only mentioning** takes up to ten words, such as `prod` or `checkout`. The channel then only gets incidents whose server or title contains one of them. Empty means all.
- Switch a channel **off** to stop it without deleting it.

Rules cannot yet send to a particular channel. Use the severity and the words to route.

### When a message cannot be delivered

Messages to these channels go through a queue stored in the database, so a restart or an outage on the other side does not lose them.

- Argus tries again for about nine hours, waiting longer each time (30 seconds, 2 minutes, 10 minutes, 30 minutes, 2 hours, 6 hours). If the other side says when to come back (HTTP 429 or 503 with `Retry-After`), Argus waits that long.
- A refusal that retrying cannot fix, such as an address that no longer exists or a wrong key (HTTP 400 to 404), stops at once.
- A message that never got through stays in **Deliveries** as failed, with the error and a **Resend** button.
- After 10 messages in a row fail, Argus switches the channel off, says why on the page, and emails the owners and admins. Switch it on again after fixing the cause.
- A channel that is off, or removed, does not receive what was queued earlier.
- If a lot of incidents open at once (a bad deploy hitting many servers), a chat channel gets the first five in a minute one by one and the rest as one summary message. PagerDuty, Opsgenie and webhooks get every incident.

**Deliveries** lists every message with its channel, incident and result, can be filtered, and exports to CSV.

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

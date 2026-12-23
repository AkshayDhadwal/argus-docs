# Slack

Connect your Slack workspace to Argus. Incidents are posted to the channels you choose, with the changes that came before them, and each incident's updates stay together in one thread. Your team can acknowledge, snooze or resolve an incident from the message itself.

## What you get

- **One message per incident** in each channel you choose, with its severity, the server or application it is on, and **What changed before**.
- **Updates in the same thread.** A new problem, an escalation and the resolution are replies under the first message. Escalations and resolutions are also shown in the channel, and the first message is edited to show the incident as resolved.
- **Buttons**: Acknowledge, Snooze 1 h and Resolve, which act as the person who clicks, with their Argus role.
- **`/argus` commands** for the open incidents, without leaving Slack.
- **Nothing to paste.** You approve Argus in Slack once. There is no webhook address to copy and no key to rotate.

## Connect Slack

You need to be an owner or admin of the Argus workspace. Installing an app in Slack may need a Slack admin's approval, depending on how your Slack workspace is set up.

1. Open **Admin → Notifications**.
2. In the **Slack** card, click **Add to Slack**.
3. Choose your Slack workspace, read what Argus asks for, and click **Allow**.
4. You come back to Argus with "Connected to *your workspace*".

One Slack workspace can be connected to one Argus workspace at a time. Argus renews its access to Slack by itself. If you remove Argus in Slack, the card shows **Reconnect needed** (see below).

## Choose the channels

1. In the Slack card, click **Add a channel**.
2. Pick a channel from the list. Public and private channels are listed; private ones are marked with a lock.
3. Choose which incidents it gets: **every incident**, **warning and above**, **high and critical**, or **critical only**.
4. Click **Add channel**, then **Send test** on the new row to check that a message arrives.

A public channel needs nothing more. For a **private channel**, first type `/invite @Argus` in that channel. Argus cannot post to a private channel it has not been invited to.

You can add several channels, for example every incident to `#ops-log` and only critical ones to `#oncall`. Each channel also has an **Only mentioning** box: type words such as `prod` or `checkout`, and it only gets incidents whose server or title contains one of them. A workspace can have up to 20 notification channels in all.

## What a message looks like

The first message of an incident shows its severity, title, where it is, and the changes recorded just before it. Later events appear as replies in its thread. When the incident is resolved, the first message is edited to say **Resolved** and its buttons are removed.

If an incident opens while a lot of others do (a bad deploy that hits 20 servers), the first five go out one by one and the rest arrive as one summary message, so the channel is not flooded. See [Notifications](notifications.md#chat-and-paging-channels).

## The buttons

Each open incident has three buttons:

| Button | What it does |
|---|---|
| **Acknowledge** | Marks the incident acknowledged and stops the "still open" reminders. |
| **Snooze 1 h** | Acknowledges it and silences escalation messages for an hour. |
| **Resolve** | Resolves it, after a confirmation. If your workspace requires fields before an incident is resolved, Argus tells you to fill them in on the incident page. |

After a click, the message shows who did it and when. The action is recorded on the incident's timeline and in the audit log as that person, with "via Slack".

### Link your Slack account first

A button only works for someone Argus knows. The first time you use one, Argus answers privately with a **Link my account** link. To link ahead of time, type `/argus link`.

1. Open the link while signed in to Argus. It works once and expires after 15 minutes.
2. Check the page: it names the **Slack user** and the **Argus account** that will be tied together.
3. Click **Link accounts**.

From then on you act as that Argus account, with its role. A **viewer** can read but not acknowledge or resolve. A member whose [custom role](team-and-roles.md) is limited to some applications or environments uses Argus itself, not Slack. Only link when you started the process yourself in your own Slack: anyone who opens a link while signed in gives that Slack user the power to act as them. Use `/argus unlink` to undo it.

## Commands

| Command | What it does |
|---|---|
| `/argus link` | Connect your Slack account to your Argus account (needed once). |
| `/argus status` | Open incidents by severity. |
| `/argus incidents` | The latest five open incidents, with links. |
| `/argus unlink` | Disconnect your Slack account from Argus. |
| `/argus` or `/argus help` | The list above. |

Answers are shown only to you.

## If delivery fails

Messages go through a queue, so a Slack outage does not lose them. Argus tries again for about nine hours, waiting longer each time and honouring Slack's own rate-limit requests. A message that Slack refuses for good, for example because the channel was deleted or archived or Argus is not in a private channel, stops at once.

Admin → Notifications → **Deliveries** lists every message and its result. A message that could not be delivered shows **Resend**. See [Notifications](notifications.md#when-a-message-cannot-be-delivered).

### Reconnect needed

If Slack stops accepting Argus's access, for example because someone removed the app or revoked it, the card turns red and says **Reconnect needed**. Owners and admins get an email. Click **Add to Slack** again to approve it. Messages that could not be sent wait in the queue until you do.

## Disconnect Slack

In the Slack card, click **Disconnect**. A panel asks you to confirm: Argus stops posting to Slack, removes the Slack channels listed here, and tells Slack to forget its access. Messages already in Slack stay. You can connect again at any time.

You can also remove Argus in Slack under **Apps**; Argus then shows **Reconnect needed**.

## What Argus can see and do in Slack

Argus asks for only these permissions:

| Permission | Why |
|---|---|
| Send messages (`chat:write`, `chat:write.public`) | Post incidents, and post in a public channel without being invited. |
| View channels (`channels:read`, `groups:read`) | Show the channel list when you choose where to post. |
| View people (`users:read`) | Name who clicked a button. |
| Slash commands (`commands`) | `/argus`. |

Argus does not read your channels' messages. It stores the access token it was given, encrypted, and never shows it.

## Troubleshooting

**"That Slack workspace is already connected to another Argus workspace."** A Slack workspace can belong to one Argus workspace. Disconnect it there first.

**The message never arrives in a private channel.** Type `/invite @Argus` in that channel. The **Deliveries** list says `not_in_channel` for these.

**A button says "Link your Argus account first".** Open the link it gives you while signed in to Argus and confirm.

**A button says your role cannot do that.** Your Argus role does not include acknowledging or resolving incidents. Ask an owner or admin to change it in [Team and roles](team-and-roles.md).

**The channel stops getting messages and shows "paused".** After 10 messages in a row cannot be delivered, Argus switches a channel off and emails the owners and admins. Fix the cause and switch it on again.

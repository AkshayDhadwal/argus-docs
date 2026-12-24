# Slack

Connect your Slack workspace to Argus. Incidents are posted to the channels you choose, with the changes that came before them, and each incident's updates stay together in one thread. Your team can acknowledge, snooze or resolve an incident from the message itself.

## What you get

- **One message per incident** in each channel you choose, with its severity, the server or application it is on, and **What changed before**.
- **Updates in the same thread.** A new problem, an escalation and the resolution are replies under the first message. Escalations and resolutions are also shown in the channel, and the first message is edited to show the incident as resolved.
- **Buttons**: Acknowledge, Snooze 1 h and Resolve, which act as the person who clicks, with their Argus role.
- **`@argus` chat.** Ask Argus why an incident happened, what changed, or what is wrong right now, in a channel or in a direct message.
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

## Routing rules

By default each Slack channel gets the incidents at or above its own severity. **Routing rules** let you decide by what the incident is, send one incident to several channels, mention people, and set a fallback. Open **Admin → Notifications → Routing rules** and click **Use routing rules**. Your current channels become rules that behave exactly the same, so nothing changes until you edit them.

A rule has:

- **Conditions.** Leave one empty to match anything. Inside a condition, any listed value is enough. Every condition you fill in must hold.

  | Condition | Matches |
  |---|---|
  | Severity | this level and above |
  | Environment | `production`, `staging`, `development`, `test`, `qa`, or your own |
  | Kind of problem | Kubernetes, application, server, service on a server, log pattern, uptime check, backup, objective (SLO) |
  | Application | the application's name |
  | Kubernetes cluster | the cluster's name |
  | Namespace | a namespace named in the Kubernetes alerts |
  | Server | the server's name |
  | Server label | a label of the server |
  | Alert rule | the name of an alert rule that fired |
  | Words | words in the title or the server's name |

  You can use `*` and `?` in a value: `checkout-*`, `prod-*`.
- **Send to** one or more Slack channels.
- **Mention**: `@here`, `@channel`, chosen people, or **whoever is on call**. On call means the people the incident's escalation policy pages first, and only those who have linked their Slack account. If nobody has, nothing is mentioned.
- **Only when the incident** opened, got more severe, has a new problem, is still open (a reminder), or is resolved. Nothing ticked means every event.
- **Stop after this rule**, to keep later rules from also sending.
- **Fallback**: a rule with no conditions that sends only when no other rule matched.
- **Send nowhere**: incidents the rule matches are deliberately not posted to Slack (development noise, say). Later rules are not tried for them.
- **Message look** for this rule (see below).

**A gap in the rules never loses an incident.** If routing is on and no rule matches an incident (or there are no rules at all), each Slack channel's own severity setting decides, exactly as before you turned routing on. Only a rule that says **Send nowhere** drops an incident.

Rules are tried from the top. Every rule that matches sends, and a channel that several rules point at gets one message with their mentions combined. Move rules with the arrows. Example:

| Rule | When | Sends to |
|---|---|---|
| Production critical | environment `production`, severity critical only | `#prod-critical`, mentions `@here` and whoever is on call |
| Kubernetes | kind of problem Kubernetes | `#kubernetes-alerts` |
| Development infrastructure | environment `development`, kind of problem server, stop | `#dev-infra` |
| Everything else | fallback | `#alerts` |

**Where does the environment come from?** Argus works it out from the best source it has: the application's own `deployment.environment` setting, then the server's labels (`env:prod`, `staging`, or a label that is just `dev`), then the cluster's name (`prod-eks-1` is production). Names such as `prod`, `prd` and `live` mean production; `stg` and `uat` mean staging; `dev` means development. **Where would an incident go?** at the bottom of the card shows, for any recent incident, what Argus sees about it (including where the environment came from), which rules match and where it would be sent. Nothing is sent. Use it to check a rule before you rely on it.

Rules only decide for Slack channels connected through the Add to Slack button. Other kinds of channel (Teams, PagerDuty, webhooks) keep their own severity filters. Turn routing off with **Turn routing rules off**; your rules are kept.

## Message look

**Admin → Notifications → Message look** controls what a Slack message shows.

- **Look**: **Compact** (a heading and the basics, for busy channels), **Standard** (the facts that matter, what changed before and links) or **Detailed** (everything, including the alert rules, the kind of problem, who has it and when it opened).
- **Show**: tick or untick any fact: status and who has it, environment, application, cluster, namespace, server, kind of problem, alert rules, assignee, when it opened, what changed before, links to the dashboards.
- **Your own title and text**: use variables such as `{{service}}`, `{{environment}}`, `{{severity}}`, `{{cluster}}`, `{{namespace}}`, `{{host}}`, `{{rules}}`, `{{assignee}}`, `{{changes}}` and `{{incident_url}}`. For example, `{{service}} is failing in {{environment}}` as the title, and `Runbook: https://wiki.example.com/{{service}}` as extra text. What a variable contains cannot change the message's formatting or mention anyone.
- **Preview** shows exactly what will be posted, for a sample incident or any of your recent incidents, and updates as you change things.
- **Send test** posts the message to a channel you choose, marked as a test and without working buttons.

A routing rule can have its own look; otherwise the workspace's look applies. Links go to the incident, and, depending on what the incident is, to the server, the application, the cluster and its logs.

The first message of an incident always shows where it stands now. When someone acknowledges it, takes it, snoozes it or resolves it, in Slack, in Argus or in the app, the message is edited to say who, within about 15 seconds. It is only edited when what it shows has changed.

## Manage the incident from its message

Each open incident's message has two rows of controls. They run the same code as the dashboard, as **your own Argus account and role**, and are recorded on the incident's timeline and in the audit log with "via Slack".

| Control | What it does | Needs |
|---|---|---|
| **Acknowledge** | Marks the incident acknowledged and stops the "still open" reminders. | acknowledge |
| **Assign to me** | You take the incident. | edit incidents |
| **Escalate** | Raises the severity one level and pages the people your escalation policy names for the new severity. | edit incidents |
| **Resolve** | Resolves it, after a confirmation. If your workspace requires fields before an incident is resolved, Argus tells you to fill them in on the incident page. | resolve |
| **Assign to…** | A people menu: anyone who has linked their Slack account and is an owner, admin or responder. Someone who has not linked is told how. | edit incidents |
| **Snooze…** | 15 minutes, 1 hour, 4 hours or 24 hours. Acknowledges the incident and silences escalation messages for that time. | acknowledge |
| **Severity…** | Critical, high, warning or info. | edit incidents |
| **⋯ menu** | **Add a note** (a window; the note goes on the timeline and into the thread), **View details** (status, who has it, the most likely cause, the latest timeline events), **Ask Argus: why did this happen?** (the assistant's explanation, in the thread, also saved as the incident's summary), and **Create a ticket** (see [Ticketing](ticketing.md)). The last two appear when the assistant is on and a ticketing tool is connected. | see below |

The message always shows where the incident stands: open or acknowledged and by whom, who is handling it, a snooze, and any ticket. When someone changes it, in Slack, in Argus or in the app, the message is edited within about 15 seconds.

A viewer, or a member whose role lacks the permission, is told so and nothing changes. A member whose [custom role](team-and-roles.md) is limited to some applications or environments uses Argus itself, not Slack.

### Link your Slack account first

A button only works for someone Argus knows. The person who connects Slack is linked automatically, because they are signed in to Argus and approve the app in Slack. Everyone else is asked once: the first time they use a button or mention `@Argus`, Argus answers privately with a **Link my account** link. To link ahead of time, type `/argus link`.

1. Open the link while signed in to Argus. It works once and expires after 15 minutes.
2. Check the page: it names the **Slack user** and the **Argus account** that will be tied together.
3. Click **Link accounts**.

From then on you act as that Argus account, with its role. A **viewer** can read but not acknowledge or resolve. A member whose [custom role](team-and-roles.md) is limited to some applications or environments uses Argus itself, not Slack. Only link when you started the process yourself in your own Slack: anyone who opens a link while signed in gives that Slack user the power to act as them. Use `/argus unlink` to undo it.

## Ask Argus in Slack

Mention `@Argus` in a channel, or send it a direct message, and ask a question in plain words:

- `@Argus why is the checkout incident open?`
- `@Argus what changed on web-1 before the disk filled up?`
- `@Argus what is wrong right now?`

In the thread of an incident's message you can say "this": `@Argus what changed before this?` Argus knows which incident the thread is about.

It is the same assistant as **Ask** in the dashboard (see [AI assistant](ai-assistant.md)): it looks at your incidents, servers, applications, changes, metrics and logs, says how sure it is, and says what it could not check. It cannot change anything. The answer has a short summary, what it found with links to the incidents, servers or applications behind it, what to check next, and the things it looked at.

**You must have linked your account first** (see above). The answer is built from what your Argus account may read, and the question counts against your hourly limit and the workspace's daily allowance, the same as in the dashboard. It is not available to a member whose role is limited to some applications or environments, because the assistant reads the whole workspace. The assistant is on by default; if an owner has turned it off in **Admin → AI**, Argus says so.

**Who sees the answer.** In a channel that Argus already posts incidents to, and in a direct message, the answer is posted in the thread, so the team sees it. Everywhere else, only you see it: Slack shows it to you alone, and it disappears when you reload. This keeps data you may read in Argus from landing in a channel whose members may not.

If your Slack workspace already has something named `@argus`, Slack calls Argus's handle `@argus2` (you may see that on the permissions screen). Choose it from Slack's suggestions when you mention it; its name on messages is still Argus. You can give the app its own picture under **Basic Information → Display Information** in the Slack app settings.

Argus reads only the messages that mention it and the ones sent to it directly. It does not read other messages in your channels.

## Commands

| Command | What it does |
|---|---|
| `/argus link` | Connect your Slack account to your Argus account (only needed if you were not asked to when you first used a button or `@Argus`; the person who connected Slack is linked already). |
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

## Argus's home tab

Open **Argus** in your Slack sidebar, then its **Home** tab. It lists the open incidents assigned to you, then the other open ones, with links, or tells you how to link your account.

## Holding back repeats

A flapping alert opens the same incident again and again. In a routing rule, **Don't repeat the same problem in the same channel for** 5 minutes to 4 hours holds back a new incident with the same title on the same resource, and a repeated kind of update to one incident, for that long. A resolution is never held back.

## Channel health

Next to each Slack channel, Argus warns you when it cannot post there: a private channel Argus has not been invited to (type `/invite @Argus` in it), an archived channel, or one that was deleted.

## Disconnect Slack

In the Slack card, click **Disconnect**. A panel asks you to confirm: Argus stops posting to Slack, removes the Slack channels listed here, and tells Slack to forget its access. Messages already in Slack stay. You can connect again at any time.

You can also remove Argus in Slack under **Apps**. The next time Argus posts or renews its access, it finds out and shows **Reconnect needed**.

## What Argus can see and do in Slack

Argus asks for only these permissions:

| Permission | Why |
|---|---|
| Send messages (`chat:write`, `chat:write.public`) | Post incidents, and post in a public channel without being invited. |
| View channels (`channels:read`, `groups:read`) | Show the channel list when you choose where to post. |
| View people (`users:read`) | Name who clicked a button. |
| Slash commands (`commands`) | `/argus`. |
| Mentions and direct messages (`app_mentions:read`, `im:history`, `im:write`) | Receive a question that mentions `@Argus` or is sent to it, and answer in the direct message. |

Argus does not read your channels' history. Slack only sends it the messages that mention `@Argus` and the ones sent to it directly. It stores the access token it was given, encrypted, and never shows it.

## Troubleshooting

**"That Slack workspace is already connected to another Argus workspace."** A Slack workspace can belong to one Argus workspace. Disconnect it there first.

**The message never arrives in a private channel.** Type `/invite @Argus` in that channel. The **Deliveries** list says `not_in_channel` for these.

**A button says "Link your Argus account first".** Open the link it gives you while signed in to Argus and confirm.

**`@Argus` says the assistant is turned off.** An owner turned it off; they can turn it on again in **Admin → AI**.

**`@Argus` answers only to me, not to the channel.** The channel is not one that Argus posts incidents to. Add it under **Admin → Notifications**, or ask in a direct message.

**A button says your role cannot do that.** Your Argus role does not include acknowledging or resolving incidents. Ask an owner or admin to change it in [Team and roles](team-and-roles.md).

**The channel stops getting messages and shows "paused".** After 10 messages in a row cannot be delivered, Argus switches a channel off and emails the owners and admins. Fix the cause and switch it on again.

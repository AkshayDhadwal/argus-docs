# Discord

Add the Argus bot to your Discord server. Incidents are posted to the channels you choose, with the changes that came before them, and each incident gets its own thread for the updates. Your team can acknowledge, assign, snooze, escalate and resolve incidents with buttons, as themselves.

## What you get

- **One message per incident** in each channel you choose, with its severity, the server or application it is on, and **What changed before**. The message is edited as the incident changes, so the channel always shows where it stands.
- **A thread per incident.** A new problem, an escalation and the resolution are posted in the thread under the message, and the message is edited to show the incident as closed.
- **Buttons and menus**: **Acknowledge**, **Assign to me**, **Escalate**, **Resolve** (it asks you privately to confirm), **Open in Argus**, a **Snooze** menu, a **Severity** menu, an **Assign to…** menu and **Add a note**. They act as the person who clicks, with their Argus role.
- **The same rules as Slack.** Routing rules (which incidents go to which channel, mentions, cooldowns), the message look and the delivery history work for Discord channels the way they do for Slack. Rules are set up in the Slack card's **Routing rules** (see [Slack](slack.md#routing-rules)); the channel list in a rule includes your Discord channels. The look preview shows Slack's layout; a Discord message carries the same facts.
- **Nothing to paste.** You approve Argus in Discord once. There is no webhook address to copy.

## Add the bot

You need to be an owner or admin of the Argus workspace, and you need the **Manage Server** permission in Discord for the server you add it to.

1. Open **Admin → Notifications**.
2. In the **Discord** card, click **Add to Discord**.
3. Choose your server, read what Argus asks for, and click **Authorize**.
4. You come back to Argus with "Added the Argus bot to *your server*".

One Discord server can be connected to one Argus workspace at a time. **You are linked automatically**: because you approved the bot in Discord while signed in to Argus, Argus knows your Discord account is you.

## Choose the channels

1. In the Discord card, click **Add a channel**.
2. Pick a channel from the server's own list (grouped by category).
3. Choose which incidents it gets: **every incident**, **warning and above**, **high and critical**, or **critical only**.
4. Click **Add channel**, then **Send test** on the new row.

The list updates by itself while it is open; **Refresh channels** reads it again at once. The bot can post in every channel it can see. To keep it out of a channel, change that channel's permissions in Discord. To add more channels, or another server, use **Add a channel** or **Add the bot to it** in the card.

## Who can use the buttons

A button works for someone Argus knows. The first time a person uses one, Argus answers privately with a link; they open it while signed in to Argus and confirm. After that their clicks run as their own Argus account:

- What they may do follows their **role** (a viewer cannot resolve, for example).
- A role limited to some applications or environments uses Argus itself, not Discord.
- Every change is recorded in the audit log as made **via Discord**.

## What the bot asks for

When you add it, Discord shows the permissions: view channels, send messages, embed links, read message history, create public threads, send messages in threads, and mention `@everyone`/`@here` (only used when a routing rule asks for a mention). It does not ask to manage your server, members, roles or messages, and it does not read what your members write.

## Disconnect

In the Discord card, click **Disconnect** next to the server. Argus removes its Discord channels and **the bot leaves the server**, so it does not stay in your member list. Messages already in Discord stay. You can add the bot again at any time.

## One-way messages without the bot

If you only want plain messages in one channel, the card also offers **Connect a channel** (pick a channel on Discord's screen; Argus gets a webhook for it) and **paste a webhook**. These channels cannot have buttons, threads or routing rules. See [Notifications](notifications.md#discord).

## Troubleshooting

**The message never arrives in a channel.** Open the **Deliveries** list. `Missing Permissions` means the bot cannot post there: give it **Send Messages**, **Embed Links** and, for threads, **Create Public Threads** and **Send Messages in Threads** in that channel's permissions.

**The card says "Reconnect needed".** The bot was removed from the server (or lost access). Click **Add to Discord** again. Messages that could not be sent wait in the queue until then.

**A button says "Link your Argus account first".** Open the link it gives you while signed in to Argus, and confirm.

**A button says it is from an older message.** The message was posted before buttons carried the incident; use the incident page, or wait for the next update.

**The thread was not created.** The bot needs **Create Public Threads** in that channel; updates are posted in the channel until it has it.

# AI assistant

**Investigate → Ask** answers questions about your workspace, and **Explain with AI** on an incident says what is happening and what to check. It only reads; it cannot change anything.

## Turn it on

It is on by default in every workspace, separately from the AI server audit. An owner can turn it off (and on again) under **Admin → AI** ("Use the AI assistant").

## What it reads, and what leaves Argus

To answer, the assistant looks at what is relevant to the question: incident titles and timelines, application and server names, metric summaries, error and log messages, and recorded changes. That is sent to the model provider. Passwords, tokens, keys, connection strings and email addresses are removed first. It reads only your workspace, and it is not available to roles limited to some applications, or to API keys.

## Ask

Type a question such as "Which applications are failing, and why?" or "What changed before the 14:20 incident?". The answer has a summary, findings with links to what it found, how sure it is (low, medium or high), what to check next, and what it could not check. It also lists the tools it used. Follow-up questions remember the last few turns.

It can be wrong. Treat a low-confidence answer as a lead, and open the links to confirm.

## Explain an incident

Open an incident and select **Explain this incident**. The explanation is saved with the incident; **Explain again** writes it with current data.

## Limits

Each person can ask 30 questions an hour, and the workspace's daily AI token limit applies. Questions and explanations are in the audit log.

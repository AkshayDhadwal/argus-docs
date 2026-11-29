# Agent updates

Choose which agent version your servers run, roll it out label by label, and know what happens if an update fails.

Agents don't update on their own. An owner or admin chooses the version, per label.

## See which version a server runs

- **Admin → Agents**: the **Version** column for every agent.
- The server page header: "agent x.y.z".

## Update agents from Argus

1. Open **Admin → Agents → Collection policy**.
2. In the policy for a label (or **All agents**), pick a version under **Agent version**. The newest is marked **(latest)**. The default is **keep what's installed**.
3. Click **Save policy**.

Agents with that label pick up the change on their next check-in (about a minute). Each agent then:

1. Downloads the release over its own secure connection to Argus.
2. Checks the release signature and every file's checksum. Only releases signed by Argus are accepted.
3. Makes sure the new version runs.
4. Restarts into it.

!!! tip "Roll out to one label first"
    Labels work as rollout rings. Set the new version on a small label first, check those servers, then set it on **All agents**.

This needs agent 0.4.0 or newer. Older agents need a reinstall.

## Automatic rollback

A new version must run healthily for 2 minutes to be confirmed. If it doesn't, it gets 3 starts. After that the agent goes back to the last confirmed version on its own and never retries the failed one.

A failed update shows in **Admin → Agents** as **unhealthy**, with the reason in the tooltip.

## Update by reinstalling

You can also run a new install command from **Add a server** on the server. The installer keeps the existing identity ("already enrolled; keeping existing identity"), replaces the binaries and restarts the service. A version installed by hand wins over one staged by a remote update.

## Older agents and new features

Some features need a minimum agent version. Argus says so where it matters, for example:

| Feature | Needs agent |
|---|---|
| Remote management (policy, restart) | 0.3.0 |
| Self-update | 0.4.0 |
| Busiest processes | 0.4.7 |
| Service discovery | 0.5.0 |
| Per-service error lines | 0.5.2 |

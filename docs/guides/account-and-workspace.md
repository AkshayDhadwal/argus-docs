# Account and workspace

Manage your email preferences, password and two-factor sign-in, rename the workspace, download your data, or delete your account.

Open your account page by clicking your email address at the top right of Argus, or go to [onebyphantom.com/account](https://onebyphantom.com/account). The header shows your email, your role and your workspace.

## Email address

Shows whether your address is **confirmed**. If it isn't, click **Send a new link**. Incident alerts reach you only once your address is confirmed.

If Argus mail to you bounced or was marked as spam, this section says **Email to ... is paused** and how to resume. See [Notifications](notifications.md#if-email-stops-arriving).

## What we email you

- **Incident alerts**: when an incident opens, stays open, or resolves in your workspace.
- **Weekly summary and setup tips**: a Monday recap of changes and incidents, and at most one setup reminder.

Tick what you want and click **Save preferences**.

## Password

Enter your current password and a new one of at least 12 characters, then click **Change password**. Your other browsers are signed out.

Signed up with Google and never had a password? The section shows **Set password** instead, with no current password needed. For safety this works only within 15 minutes of signing in with Google; sign out and in again if it says so.

Forgot your current password? Use **Reset it by email**. See [Reset your password](../getting-started/sign-up.md#reset-your-password).

## Two-factor sign-in

Set up, manage recovery codes, or turn off two-factor sign-in. See [Turn on two-factor sign-in](../getting-started/sign-up.md#turn-on-two-factor-sign-in).

## Workspace name

Owners can rename the workspace (1 to 60 characters). The name is shown in emails. Members and servers are managed in [Admin](team-and-roles.md).

## Download your data

Click **Download my data** to get a JSON file with your account, sessions, devices and the actions you took.

Owners and admins also get the workspace's members, servers, agents, alert rules, incidents, changes and audit log.

Metrics and log lines aren't included.

## Delete your account

At the bottom of the account page, under **Delete my account**. You need your password.

What happens depends on your role:

=== "You're the only owner"

    **The workspace is deleted with your account**:

    - Its servers are disconnected at once.
    - All its changes, incidents, alert rules, keys, metrics and logs are deleted.
    - Teammates who belong to no other workspace are deleted too.

    To keep the workspace for your team, first make someone else an owner in **Admin**.

    To confirm, type the workspace ID shown on the page, and your password.

=== "Anyone else"

    Your account and personal data are deleted, and you leave the workspace. The workspace and its servers stay for the rest of the team.

This can't be undone. Download your data first if you might need it.

Database records are deleted immediately, and metrics and logs within minutes. Copies inside encrypted disaster-recovery backups expire on their own: daily backups after 35 days, monthly backups after 365 days. They're never used except to recover from a disaster.

!!! warning "Remove the agent from your servers"
    Deleting the workspace disconnects the agents, but the agent software stays installed on your servers. Uninstall it from each one: see [Uninstall the agent](../agent/uninstall.md).

!!! note
    Account deletion needs your password. If you signed up with Google and never set one, first set a password in the **Password** section of this page (within 15 minutes of signing in with Google).

## Sessions

A browser session lasts up to 12 hours. **Sign out** (top right) ends it. Changing or resetting your password signs out your other browsers.

## Getting help

The **Help** menu in the top bar links to the documentation, the community and **Contact support**. Messages you send while signed in are listed under **Help → My requests** with their status (Waiting for us, Answered, Closed) and our replies; you can answer from the same page, and replies also reach you by email.

You can attach up to three screenshots (PNG, JPEG, GIF or WebP, 2 MB each). Only you and the Argus team can open them. The form shows what will be sent with your message (your email, workspace, role, the Argus version and, if you came from a page, that page's path) and lets you leave the page out.

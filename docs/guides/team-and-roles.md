# Team and roles

Invite teammates, choose what each person can do, and review who did what in the audit log.

<figure class="argus-video"><video controls preload="none" poster="../../videos/invite-teammate.jpg" src="../../videos/invite-teammate.mp4"></video><figcaption>Inviting a teammate and choosing their role</figcaption></figure>

## Roles

Every member of a workspace has one role.

| What they can do | Owner | Admin | Responder | Viewer |
|---|:-:|:-:|:-:|:-:|
| See servers, logs, incidents, deploys, capacity, security, rules | Yes | Yes | Yes | Yes |
| Send integration requests | Yes | Yes | Yes | Yes |
| Acknowledge, snooze and resolve incidents | Yes | Yes | Yes | |
| Mark security findings expected or resolved | Yes | Yes | Yes | |
| Add servers, manage enrollment tokens and agents | Yes | Yes | | |
| Stop monitoring and remove servers | Yes | Yes | | |
| Change alert rules | Yes | Yes | | |
| Approve monitoring configuration, run AI audits, close setup tasks | Yes | Yes | | |
| Create and revoke deploy keys | Yes | Yes | | |
| Invite members, change roles, remove members | Yes | Yes (not owners) | | |
| Open the **Admin** page | Yes | Yes | | |
| Turn the AI audit on or off | Yes | | | |
| Grant or remove the owner role | Yes | | | |
| Rename the workspace | Yes | | | |

The person who signs up is the workspace's first owner. A workspace always keeps at least one owner.

## Invite a teammate

Owners and admins:

1. Open **Admin** and scroll to **Users**.
2. Enter the person's email address and pick a role. The default is **responder**. Only owners can invite owners.
3. Click **Invite**.

What happens next depends on the address:

- **New to Argus:** Argus emails them a **one-time setup link**, valid for 24 hours. They open it, set a password of at least 12 characters, and land in your workspace. You also see the link once, in case the email doesn't arrive.
- **Already has a confirmed Argus account:** they're added to your workspace at once, and get an email saying so.
- **Has an Argus account that isn't confirmed yet:** Argus refuses. Ask them to confirm their email (or use **Forgot your password?** on the sign-in page), then invite them again.

The new member appears in the Users list with **(invited)** until they set a password.

!!! note
    If a setup link expires, remove the pending member and invite them again to get a new link.

## Change a role

In **Admin → Users**, pick a new role from the list next to the person. It takes effect immediately. Only owners can give or take away the owner role.

## Remove a member

In **Admin → Users**, click **remove**. Their sessions end and their phones stop receiving alerts for this workspace. You can't remove yourself, and you can't remove the last owner. Only owners can remove owners.

## Email alerts per member

The **Email alerts** column in **Admin → Users** shows who gets incident emails. Owners and admins can tick or untick it for anyone. Each person can also change it on their own account page. See [Notifications](notifications.md).

The **Phones** column shows how many devices each person has signed in on the Android app. The **Phones** section below the users lists each one; click **revoke** for a lost phone: it is signed out at once and gets no more pages.

## Audit log

**Admin → Audit log** shows the latest 50 actions in the workspace: when, who, what, the target and the IP address. It records actions such as invites, role changes, removals, enrollment tokens, agent revocations, rule changes, preset changes, incident actions, AI audits and password resets.

The full history is part of the workspace export on your account page (owners and admins). See [Account and workspace](account-and-workspace.md#download-your-data).

## Belonging to several workspaces

One Argus account can be a member of more than one workspace. Argus currently has no workspace switcher: when you sign in, you land in one of them. To work in a different workspace, use a separate account for it.

## Custom roles

The four built-in roles are viewer, responder, admin and owner. For anything in between, owners and admins open **Admin → Custom roles** and build a role on viewer or responder:

- **What it can do:** acknowledge and snooze incidents, resolve incidents, declare and edit incidents, change alert rules, uptime checks, objectives, or on-call. A role holds exactly the permissions you tick.
- **Parts of Argus it opens:** untick Servers, Kubernetes, Applications, Websites, Logs, Incidents or Manage to take that area away.
- **Limit to some resources:** list application names (`payments-*` matches a prefix), environments (`production`), servers and Kubernetes clusters to limit a person to them. They then see only those, and the incidents that concern them (an incident is theirs when its main resource, or any alert in it, is on their list); they can acknowledge or resolve only those. Pages that sum up the whole workspace (fleet, capacity, security, deployments, the incident report, alerts, logs, websites, integrations, the metric explorer) stay closed to such a role, because they are not filtered per resource.

Give someone a custom role from the **Role** menu on their row, or when you invite them. People, API keys, agents, devices, notification channels and the audit log stay with owners and admins whatever a custom role says. Deleting a role returns its people to the role it was built on.

### Teams

A team is a named list of applications, environments, servers and clusters, kept once under **Admin → Custom roles → Teams**. Tick a team in a role and the role gets its list; change the team and every role that uses it follows. A team that a role uses cannot be deleted.

## Single sign-on

Owners open **Admin → Single sign-on** to let people sign in through their own OpenID Connect identity provider (Okta, Microsoft Entra, Google Workspace, Keycloak, Amazon Cognito and others):

1. **Prove your domain.** Add the domain of your people's work addresses and create the DNS TXT record shown (`_argus-verify.<domain>`). Argus checks it before the domain counts. A domain can belong to one workspace, and public mail domains (gmail.com and so on) cannot be added.
2. **Connect the provider.** Register Argus there as a web application with the redirect address shown, then enter the issuer address, client id and client secret. Argus reads the provider's discovery document and refuses a provider that does not check out. The secret is stored encrypted and never shown again.
3. **Map groups to roles.** Name the claim that carries groups (`groups` for most providers, `cognito:groups` for Amazon Cognito) and list which group gives which role: viewer, responder, admin or a custom role, never owner. The first listed group a person is in decides. People in no listed group are refused, or get a default role if you set one.

People then choose **Sign in with SSO** on the sign-in page and type their work address. Their role follows their groups at every sign-in, so removing someone from a group ends their access at their next sign-in. Owners keep their role and can always use a password. **Require SSO** stops other members using a password or Google.

An address outside a proved domain, an address the provider has not confirmed, and an address that already has an account in another workspace are refused. Not supported: SAML, and automatic provisioning or removal (SCIM).

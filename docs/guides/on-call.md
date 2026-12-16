# On-call and maintenance windows

**Manage → On-call** says who is paged, who is paged next, and when planned work should keep quiet. Everyone in the workspace can see it; owners and admins change it.

## Rotations

A rotation is a list of people who take turns. Choose a daily or weekly hand-over, the hour, your time zone and the date the first person starts. The page shows who is on call now and until when. An **override** puts someone else on call for a period, for example cover for a holiday.

## Escalation policies

A policy answers "what if nobody answers?". It applies to incidents at or above a minimum severity (when several policies match, the strictest minimum wins) and has up to six steps:

| Step | When it is paged |
|---|---|
| 1 | At once. |
| 2 and later | After the delay you set, only if the incident is still not acknowledged. |

Each step pages people, whoever is on call on a rotation, or everyone. Pages go by push and email to those people; shared channels such as Slack are told with the first step. Acknowledging, resolving or snoozing the incident stops the chain, and the incident's timeline shows every page.

Without a policy, everyone in the workspace is told, as before. A rotation with nobody in it never swallows a page: everyone is told.

## Maintenance windows

For planned work, add a window with a start and an end, and optionally part of a server or application name. While it runs, nothing is sent for matching incidents. They still open, and their timeline says they were muted. If one is still open when the window ends, the first step is paged then.

## From a script

The same things are in the [API](api.md): `GET /api/v1/oncall` and the `/api/v1/oncall/…` endpoints, with an admin-scope key.

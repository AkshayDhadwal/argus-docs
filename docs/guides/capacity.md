# Capacity and forecasts

See when disks and memory will run out: short-range forecasts for the next hours and days, and a capacity plan for the coming months.

Argus has two views:

| | Forecast | Capacity |
|---|---|---|
| Where | Each server page, and **Predicted risks** on Fleet | The **Capacity** page, and each server page |
| Looks ahead | Hours to 14 days | Up to a year |
| Based on | The server's trend over the last 3 days | Daily peaks over the last 30 to 90 days |
| Needs | 12 hours of history (2 days for "unusual") | 14 days of history |

## Forecasts

Forecasts warn you before a limit is reached. Each server page has a **Forecast** section; the most important ones also appear as **Predicted risks** on the Fleet page.

There are three kinds:

- **May reach a limit**: a disk or memory that may reach a threshold, with an estimated time ("in ~3 days") and a likely range.
- **Unusual now**: a value that's unusual for this time of day (or week). Needs 2 days of history to learn the server's normal day, 2 weeks for its normal week.
- **May hang or kill processes within the hour**: memory or IO pressure that often comes before a hang or the kernel killing processes.

Each forecast shows:

- A **confidence** level.
- **Evidence**: the numbers it's based on.
- **What to do**.

Forecasts need a clear rising trend. Spikes alone don't count. When nothing is trending toward a limit within 14 days, the section says so.

### How accurate are forecasts?

Every forecast is recorded when it's made and checked against what happened later. In **Admin → Prediction accuracy** you see, per predictor:

- **Confirmed**: the limit was reached in the predicted window.
- **Expired**: it wasn't.
- **Withdrawn**: the trend went away before the window, for example after a clean-up.
- **Precision** and the **median warning** time, once enough forecasts have resolved.

## Capacity

Open **Capacity** in the top bar. For each disk and each server's memory, Argus projects when it would reach **85%** at its busiest, from the daily peaks of the last 30 to 90 days.

| Column | Meaning |
|---|---|
| Server | Click to open the server's capacity section. |
| Resource | Memory or a disk (mount point), with its total size. |
| Peak this week | The highest use this week. |
| Growth per 30 days | How many percentage points the peak grows per 30 days, or "about level". With a confidence level. |
| Reaches 85% | The estimated date, and "as early as" for the faster case. "Not within a year" when growth is slow. |
| Add for 90 days | How much capacity to add to stay below 85% for the next 90 days. |

Rows that need action show what to do and the evidence underneath.

Capacity planning starts after **14 days** of history. Until then a row says "Not enough history yet" and how many days are available.

!!! note
    A capacity plan is a projection from the trend so far, not a guarantee. Growth changes with traffic, releases and clean-ups.

Read-only images and pseudo filesystems (for example snap mounts) are left out.

## Related

- [Alert rules](alert-rules.md): the **Disk almost full** and **High memory** rules alert when a limit is actually reached.
- [Servers](servers.md#forecast)

# Finding your way around

The menu is the same on every page: **Home**, **Servers**, **Kubernetes**, **Applications**, **Investigate** and **Manage**.

| Menu item | What is in it |
|---|---|
| **Home** | One card per product, the worst open incidents, and what to set up next. |
| **Servers** | Fleet, Servers, Capacity and Security (tabs under the menu). |
| **Kubernetes** | Your clusters, workloads, pods and what changed. |
| **Applications** | Your services: requests, errors, slow calls and deploys. |
| **Investigate** | Incidents, Logs and Deploys, for all products. |
| **Manage** | Integrations, Alert rules and, for owners and admins, Admin. |

Under the menu, a small label says which part of Argus the page belongs to (a product, or *All products* for the shared pages), and the tabs for that section.

## Home

Each product card shows its state:

- **Nothing set up**: the card offers to add the first server, cluster or application. In an empty workspace Home asks what you want to monitor first.
- **No server is being monitored**: every server was stopped on purpose (**not monitored**). The card links to Servers.
- **Stale**: nothing has arrived for 5 minutes. The card says how long and to check the agent.
- **Live**: the card shows **Latest data … ago** with its numbers.

When incidents are open, Home lists the three worst with severity, title and resource.

## Going back

On a detail page (an incident, a server, a cluster, an application) the first link at the top returns to the list as you left it, for example Incidents filtered to open. The Fleet and Servers tabs keep the time range, label and grouping. Other pages do not carry filters between them.

## Searching, sorting and saved views

Every list can be sorted: select a column header (again for descending, a third time to go back). Lists of six or more rows also have a search box and a **Columns** menu where you choose which columns to show and in what order.

The **Views** menu saves what you set up under a name. A view is yours, or, if you are an owner or admin, shared with the workspace. Tick **open it by default** to make a view the one you land on for that list. Add `?view=<name>` to a page's address to open a particular saved view.

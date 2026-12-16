# Metric explorer, dashboards and time ranges

## Any time range

Pages with the 1h / 6h / 24h buttons (a server, a service, a Kubernetes cluster or pod) also have **Custom…**: choose a start and an end (from a minute to 30 days) and every chart on the page, and its logs and changes, show that window. **Drag across any chart** to zoom the whole page to that span. Choose a preset, or **Back to**, to leave the custom window.

## Metric explorer

**Investigate → Explore** plots any metric Argus receives.

1. Start typing a metric name and pick one.
2. Choose how to show it: average, sum, minimum, maximum, count of series, rate per second (for counters), or p50, p95 and p99 (for histograms such as request duration).
3. Optionally **group by** up to four labels (such as `service.name` or `host.name`) and add **filters**.
4. Tick **Compare with the previous period** to overlay the period before as dashed lines.
5. Choose a window and select **Run**. Drag across the chart to zoom.

**The query behind it** shows the exact query, and the address of the page can be shared.

## Dashboards

Give a chart a title and save it to a new or existing dashboard under **Investigate → Dashboards**. A dashboard shows its charts together under one time window, with the same picker and zoom. A dashboard is private to you, or, if you are an owner or admin, shared with the workspace.

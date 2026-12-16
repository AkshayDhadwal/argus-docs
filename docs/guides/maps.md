# Service map, Kubernetes map and where an application runs

## Service map

**Applications → Service map** draws your services from their traces: every service, the services it calls, and the databases, caches, queues and outside APIs it depends on. Each link shows how many calls it carried, how many failed and its p95 latency. A thicker line is more traffic; amber means 1% or more of the calls failed, red 5% or more. Hover a service to see only its links, select it to open it, search by name, filter by environment and choose a window from 15 minutes to 24 hours. The same links are listed as a table under the map.

A link between two services appears when a request from one carries on into the other, so both need to send traces.

## Kubernetes map

A cluster's **Map** tab shows how traffic reaches your workloads and where they run: **Ingress → Service → workload → node**. A problem is outlined in red: a service with no ready endpoint, an ingress rule pointing at a service that does not exist, a crash-looping or stalled workload, or a node that is not ready. Choose a namespace to narrow it down.

## Where an application runs

An application's page has a **Runs on** panel: the server, or the Kubernetes pod and node, it was seen on, with whether that server is reporting, its recent changes and its open incidents. Argus finds this from the host or pod the application's telemetry names. The Python SDK sends the host name; for other SDKs, set `OTEL_RESOURCE_ATTRIBUTES=host.name=$(hostname)`. If your application sends nothing, owners and admins can choose the server on the page.

When an application has an incident, changes made on the server it runs on are offered among its possible causes.

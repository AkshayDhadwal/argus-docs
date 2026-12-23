# Kubernetes: autoscalers, budgets, operators and managed clusters

A cluster's **Scaling & operators** tab shows what production clusters depend on and what often explains an incident. It needs the Argus agent 0.12.4 or later and a current install (re-apply the manifest or `helm upgrade`, which adds read-only list permissions for the kinds below).

## Autoscalers

Each HorizontalPodAutoscaler shows what it scales, its replicas now, wanted, minimum and maximum, and each metric as now / target. A pill appears when it is **limited** (it wants more replicas than its maximum) or **cannot read its metric**. Either is a cluster problem: the workload is not getting the capacity it needs.

## Disruption budgets

Each PodDisruptionBudget shows what it requires, how many pods are healthy and how many disruptions are allowed. **0 allowed** means draining a node that holds these pods will wait. A budget with fewer healthy pods than it requires is a cluster problem.

## Operators and custom resources

Argus reads the status of the custom resources of three common operators, and lists every custom resource definition in the cluster:

- **cert-manager**: Certificates, Issuers and ClusterIssuers. A certificate that is not ready, or expires within 14 days, is a problem.
- **CloudNativePG**: database Clusters, with their phase and ready instances.
- **Argo CD**: Applications, with sync and health. Anything other than Healthy or Progressing is a problem.

These findings join the cluster's verdict and the existing **Kubernetes cluster problems** alert rule. A kind whose operator is not installed is skipped.

## Quotas and limits

Resource quotas and limit ranges are listed per namespace on the **Namespaces** tab, and a workload that cannot create pods because of a quota says so.

## Managed clusters (EKS, AKS, GKE)

The agent runs as a DaemonSet and reads the Kubernetes API, so it does not depend on who hosts the control plane.

- **EKS**: works on EC2 node groups. Nodes on **Fargate** cannot run a DaemonSet; Argus lists their pods from the API instead and says the node is not covered.
- **AKS and GKE**: standard node pools work the same way. **GKE Autopilot** restricts host access, so the node agent cannot run there; use a Standard cluster for full per-node metrics.

Argus is tested end to end on local test clusters. The notes above about Fargate and Autopilot follow how those platforms restrict DaemonSets and host access; they have not all been run on the real services. Tell us what you find.

## How fresh the cluster pages are

Every cluster page says how old its data is. Each node's agent reports pods and usage every 30 seconds. The agent that reads the whole cluster (the cluster reader) looks at workloads, events and nodes in the same way:

- **Rollouts, scaling and restarts** are noticed within 10 seconds. The reader also checks Deployments, StatefulSets, DaemonSets and Warning events every 10 seconds, so a new image or a failing pod shows under **Changes** within seconds of Kubernetes recording it (agent 0.12.10 or later; before that, 30 seconds).
- **Node readiness** comes from the Kubernetes API, not from the node's own agent. A node that Kubernetes marks NotReady counts as NotReady within about a minute, and a node that has been deleted from the cluster drops out of the node list once its agent has been quiet for 90 seconds, without waiting for the five-minute "not reporting" limit. This needs the cluster reader to be running; if it is not, Argus falls back to the node's own agent.
- **Volumes, services, ingresses and the rest of the inventory** refresh every 30 seconds.

Kubernetes itself takes time to notice a dead node (40 seconds or more) and to schedule a new pod, and Argus can only show what the API has recorded.

## Mesh traffic (Istio and Linkerd)

A cluster's **Mesh traffic** tab shows requests between services as the mesh sidecars see them, which pod status alone cannot: every pod can be ready while the service they make up is unreachable.

The node agent (0.12.5 or later) reads the metrics port of each `istio-proxy` or `linkerd-proxy` sidecar on its node and keeps only counters: requests per destination service, caller and outcome, and latency. For each service the tab shows requests per second, how many failed (a 5xx answer, or no answer at all), p95 latency and the top callers. A service is **Failing** when at least 20 requests were made in the window and a fifth or more failed. For a failing service, the tab names the network policies in its namespace that select its pods and limit ingress, and says whether they deny everything.

Failing services also appear in the cluster's verdict and in the **Kubernetes cluster problems** alert. Linkerd traffic is shown inbound per workload, without caller names. Argus does not read other meshes.

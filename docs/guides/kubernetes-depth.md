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

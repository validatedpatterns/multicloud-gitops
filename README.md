# Argo CD Separation

Proof of concept forked from [validatedpatterns/multicloud-gitops](https://github.com/validatedpatterns/multicloud-gitops).
One Git repository on `main` is the source for two Advanced Cluster Management hubs.
Each spoke runs two Argo CD instances: platform configuration in `openshift-gitops`, and business applications in `apps-gitops`.

Application images are built from [claudiol/bank-demo-apps](https://github.com/claudiol/bank-demo-apps).
The Python tree is the `py` workload. The Java tree is the `java` workload.
This repository does not store credentials, pull secrets, or kubeconfigs.

## Hubs and spokes

| Hub | Variant file | Spokes | clusterGroup label |
| --- | --- | --- | --- |
| foundation1 | `values-foundation1.yaml` | py-dev, java-dev, py-test, java-test | `py-dev-config`, `java-dev-config`, `py-test-config`, `java-test-config` |
| foundationX | `values-foundationX.yaml` | py-prod, java-prod | `py-prod-config`, `java-prod-config` |

foundation1 manages dev and test. foundationX manages production.
Import a spoke into the hub that should manage it and set the label:

```bash
oc label managedcluster py-dev clusterGroup=py-dev-config
```

Advanced Cluster Management loads `values-<clusterGroup>.yaml` from the repository root.
Those paths are symlinks into `environments/<env>/`.

## Two Argo CD instances on every spoke

The platform clustergroup is reconciled by the cluster-scoped `openshift-gitops` instance:

<<<<<<< HEAD
1. Sync wave -1 installs cert-manager and the external-secrets operator, then applies the platform chart (network policy, and on the Java production spoke a sharded IngressController).
=======
1. Sync wave -1 installs cert-manager and the external-secrets operator, then applies the platform chart (network policy, and on the java production spoke a sharded IngressController).
>>>>>>> 36446c4 (Separate platform and application Argo CD on each spoke.)
2. Sync wave 0 installs a namespace-scoped Argo CD named `apps-gitops`.
3. Sync wave 1 creates Application objects in the `apps-gitops` namespace.

`apps-gitops` reconciles only those Applications.
Its AppProject denies cluster-scoped resources, and its controller ServiceAccount has a Role only in the workload namespace (`py-app` or `java-app`).
It cannot install operators, change ingress, or grant itself cluster-admin.

Production turns on `ha.enabled` for `apps-gitops`.
The platform instance remains the OpenShift GitOps instance in `openshift-gitops`.

## Install

The default variant is foundation1.

```bash
./pattern.sh make install
```

On the production hub:

```bash
TARGET_VARIANT=foundationX ./pattern.sh make install
```

Give the production hub and its spokes a read-only Git credential.
Do not store that credential in this repository.
A direct push from a production cluster should fail.

Confirm both instances:

```bash
oc get argocd -A
```

Expect `openshift-gitops` in `openshift-gitops` and `apps-gitops` in `apps-gitops`, both Available.

## Applications

| Workload | Namespace | Dev build |
| --- | --- | --- |
| py | py-app | in-cluster BuildConfig, tag `dev` |
<<<<<<< HEAD
| Java | java-app | in-cluster BuildConfig, tag `dev` |
=======
| java | java-app | in-cluster BuildConfig, tag `dev` |
>>>>>>> 36446c4 (Separate platform and application Argo CD on each spoke.)

`source.contextDir` in each application chart selects the directory in bank-demo-apps.
That directory name is defined by the application repository.

Dev builds the image into the spoke ImageStream.
Test uses tag `qa-1` and runs a PostSync smoke check against the Service.
Production uses tag `release-1`, runs two replicas, and does not build from `main`.
The Python production spoke has no Route.
The Java production spoke labels its Route `ingress: public` and publishes it through the `java-public` IngressController.

Set `image.registry` in the environment file when a spoke should pull a promoted image from a shared registry.
An empty registry means the ImageStream in the application namespace.

## Promotion

Promotion is a pull request on `main` that copies a tested tag from one environment file to the next, for example from `environments/dev/values-py-dev-apps.yaml` to `environments/test/values-py-test-apps.yaml`, and later to `environments/prod/`.
Keep every environment on `main`.

`.github/CODEOWNERS` maps each path to the intended approval role.
This account has one maintainer, so every rule currently names `@claudiol`.
Replace those entries with platform, application, qa, release, and security teams when they exist.

Recommended protection for `main`:

- Require a pull request before merging.
- Require review from code owners.
- Dismiss approvals when new commits are pushed.
- Let production clusters use a read-only deploy credential.

## Layout

```text
values-global.yaml
values-foundation1.yaml
values-foundationX.yaml
environments/{dev,test,prod}/values-{py,java}-{env}-{config,apps}.yaml
charts/hub/acm-clusters/
charts/spoke/py-platform/
charts/spoke/java-platform/
charts/spoke/apps-argocd/
charts/spoke/apps-bootstrap/
charts/spoke/py-apps/
charts/spoke/java-apps/
```

<<<<<<< HEAD
How the spoke charts divide platform Argo CD from `apps-gitops` is described in `charts/spoke/README.md`.

=======
>>>>>>> 36446c4 (Separate platform and application Argo CD on each spoke.)
`charts/hub/acm-clusters` records the label contract.
It does not create cloud ClusterDeployment objects.

## Acceptance checks

| Check | What to look for |
| --- | --- |
| Dual Argo CD | `oc get argocd -A` shows both instances Available |
| Wave order | platform chart, then `apps-gitops`, then the business Application |
| Blast radius | an Application from `apps-gitops` that creates a ClusterRole or Subscription is rejected |
| Hub isolation | foundation1 lists only dev and test; foundationX lists only prod |
| Production network | java-prod serves the public Route; py-prod has no Route |
| Git write from prod | push with the production credential is rejected |

# Topic 1 — Indicators of Compromise (conceptual, behaviour-based)

Because this is a conceptual variant, these are **behavioural / telemetry IoCs**, not hashes of a non-existent sample. They are what a defender would actually hunt for.

## Kubernetes audit log

- Pod `create`/`exec` where `user.username` is a **service account** (`system:serviceaccount:*`) rather than a human/CI user.
- `get`/`list` on `secrets` immediately followed by `create` on `pods` from the same SA within a short window.
- `selfsubjectaccessreviews` / RBAC enumeration from a workload identity (recon of its own permissions).
- API calls from a Pod IP that normally serves application traffic only.

## Node / container runtime

- Container process opening `/var/run/docker.sock`.
- Reads of `/var/run/secrets/kubernetes.io/serviceaccount/token` followed by outbound TLS to the API server from an unusual process.
- Unexpected `kubectl`/`crictl`/`docker` binary appearing inside a container image that never shipped one.

## Network

- East-west connections between pods that have no application reason to talk.
- New image pulls from unapproved registries initiated by a running pod.
- Spikes in API-server traffic (6443) originating from workload subnets.

## Correlation signal (highest value)

The **worm loop closing**: a pod reads its token → enumerates secrets/RBAC → creates/execs a workload on another node → that new workload repeats the pattern. Alert on the *recurrence across hosts within minutes*.

> Replace/extend with concrete field names from your own cluster's audit policy when you test against sample logs.

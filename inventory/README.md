# Asset register and evidence

[Project overview](../README.md) · [Compute](../compute/README.md) · [Applications](../services/README.md)

The December 2026 inventory used existing management sessions and read-only views. The operator supplied the core switch model, placement rationale and history of experiments. Historical incidents are identified separately. Proposed tests appear in the [roadmap](../roadmap.md).

| Role | Hardware or platform | Evidence |
|---|---|---|
| HV-A | Core i5, 4 logical CPUs, about 16 GiB visible RAM | PVE and Linux inventory |
| HV-B | Two Xeon E5 processors, 56 logical CPUs, about 94 GiB visible RAM | PVE and Linux inventory |
| EDGE | Intel platform, OPNsense | Interface, route and service views |
| CORE | Allied Telesis AR-G580 | Operator and earlier documentation |
| AP | ASUS RT-AX53U, MediaTek MT7621 | OpenWrt board, bridge and process inventory |

## Guest accounting

| Host | Running | Stopped | Templates | Running vCPU | Configured RAM in GiB |
|---|---:|---:|---:|---:|---:|
| HV-A | 3 | 1 | 2 | 10 | 11 |
| HV-B | 11 | 7 | 1 | 64 | 85 |

The cluster held 25 QEMU objects. Counts separate ordinary stopped guests and templates. CPU and memory figures are allocations for running guests.

| Running group | Count | Evidence boundary |
|---|---:|---|
| Domain controllers | 2 | Guest OS, directory records and virtual adapter correlation |
| Monitoring | 1 | Running services, packages and database mount |
| Container host | 1 | Engine, Compose inventory and system services |
| GitLab and runner VM | 2 | GitLab services confirmed, runner role based on VM label |
| Remote desktop roles | 3 | Two broker labels and one session host label |
| Certificate services | 1 | Enrollment records and VM label |
| Linux practice and network simulation | 2 | Linux OS check and simulation guest label |
| Network integration | 2 | Dual-interface guest and a separate perimeter workload |

The operator keeps Jenkins and Kubernetes practice guests stopped until needed. Their labels do not establish active deployment. No LXC guest was listed.

# 04 · Compute and virtual networking

[Atlas](README.md) · [Engineering notes](../compute/README.md)

```mermaid
flowchart TB
  C["PVE cluster · Corosync"] --- A["HV-A"]
  C --- B["HV-B"]
  A --> X["VLAN-aware bridge"]
  B --> Y["Per-tag bridges"]
  X --> G["3 running guests"]
  Y --> H["11 running guests"]
  G --- D["DC-A"]
  H --- F["DC-B"]
```

Counts exclude stopped guests and templates. Each controller belongs to its host’s running guest count.

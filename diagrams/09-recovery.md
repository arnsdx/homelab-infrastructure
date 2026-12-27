# 09 · Backup scope and recovery boundary

[Atlas](README.md) · [Engineering notes](../disaster-recovery/README.md)

```mermaid
flowchart LR
  V["Selected guests"] --> J["Scheduled vzdump"]
  J --> A["VM archives"]
  A -.-> T["Proposed isolated restore"]
  T -.-> B["Check boot and mounts"]
  B -.-> C["Verify application data"]
```

Solid arrows show configured image creation. Dotted arrows show proposed acceptance tests.

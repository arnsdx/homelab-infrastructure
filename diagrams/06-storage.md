# 06 · Storage and disk dependencies

[Atlas](README.md) · [Engineering notes](../storage/README.md)

```mermaid
flowchart TB
  A["SATA SSD"] --> T["LVM thin pool"]
  T --> GA["Guest disks"]
  N["NVMe"] --> F["LVM"]
  F --> OS["Monitor boot disk"]
  H["MD RAID10"] --> R["ext4 directory"]
  R --> DATA["Monitor database disk"]
  R --> OTHER["Additional VM disks"]
  B["MD RAID1"] --> AR["VM archives"]
  SMB["OpenWrt SMB"] -->|CIFS| ISO["ISO mounts"]
```

Selected storage dependencies. The system and database volumes illustrate separate guest disk placement.

# Storage by workload

[Storage diagram](../diagrams/06-storage.md) · [Recovery workflow](../disaster-recovery/README.md)

| Layer | Implementation | Use |
|---|---|---|
| Host system | SATA SSD, LVM and ext4 | Hypervisor OS |
| Guest blocks | LVM-thin and conventional NVMe LVM | Virtual system disks |
| Guest files | Linux MD RAID10 with ext4 | Directory-backed guest images and data disks |
| Archive files | Linux MD RAID1 with ext4 | Scheduled VM images |
| Shared installation media | OpenWrt SMB and PVE CIFS mounts | Installation images |

## Tracing a PostgreSQL write

The monitoring service uses a local PostgreSQL 17 cluster. Its data directory resolves to a dedicated ext4 mount. The guest sees a second virtual disk and PVE places it on directory storage. Linux MD provides the underlying block device. The guest boots from a separate NVMe-backed volume.

This trace informs capacity checks. Free space inside ext4, unallocated LVM extents and thin-pool data usage describe different constraints. I inspect the layer that will actually receive a write and identify all other workloads sharing its backend.

For array observation, compare the configured layout, member state and background work with the filesystem and VM placement. [Array diagnostics](../incidents/04-raid.md)

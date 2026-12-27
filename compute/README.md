# Compute and boot paths

[Cluster view](../diagrams/04-compute.md) · [Asset register](../inventory/README.md)

Both PVE 9 hosts run Debian 13. Corosync uses knet on Management. The cluster reported quorum during inventory. Its shared configuration includes local and directory-backed authentication realms. A scheduled realm synchronization task is enabled.

## Placement

HV-A runs a domain controller, a broker-labelled VM and the container host. HV-B carries the larger workloads, including the network simulator with 32 GiB of configured memory and GitLab with 16 GiB. VM size, data placement and network attachment are the first inputs to a migration review.

## Boot contract

| Example | Firmware or device observation | Check during migration |
|---|---|---|
| Broker-A | OVMF, first disk on SCSI | Include firmware state and verify boot order |
| Broker-B and Sessions | IDE first despite a configured SCSI controller | Identify the actual operating system disk |
| Monitor | SCSI system and data disks on separate backends | Verify boot first, then the database mount |

VirtIO SCSI single is common. A template also declares PVSCSI. A controller type alone cannot identify the device selected by firmware. [Boot-order incident](../incidents/03-boot.md)

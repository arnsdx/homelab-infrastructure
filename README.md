# HomeLab infrastructure

[Русская версия](README.ru.md) · [Topology](diagrams/01-overview.md) · [Asset register](inventory/README.md) · [Case studies](incidents/README.md)

I run a home lab to practice operating Windows and Linux services across a routed network. This portfolio follows three engineering questions. Where does a workload run? Which services does it depend on? What evidence shows that a change worked?

**December 2026 snapshot** · Two Proxmox VE hosts · 14 running VMs · Nine routed VLANs · Two domain controllers

| Area | Implementation |
|---|---|
| Compute | Proxmox VE 9, Corosync, QEMU, 60 logical CPUs and about 110 GiB visible RAM |
| Network | Allied Telesis core, OPNsense routing and firewall, OpenWrt wireless access |
| Identity | Windows Server 2022 and 2025, AD DS, DNS, Kerberos, Group Policy |
| Data | Linux MD, LVM, ext4, SMB, PostgreSQL and Redis |
| Applications | Debian 13, Ubuntu 24.04, GitLab CE, Docker Compose, nginx |
| Operations | Zabbix 8, Agent 2, SNMP discovery work and scheduled Proxmox VM backups |

## Three engineering cases

- **[Replacing a domain controller](incidents/01-directory.md).** Checked directory replication in both directions across five naming contexts and correlated guest identity with virtual hardware.
- **[Migrating a Linux guest](incidents/03-boot.md).** Traced a boot failure through firmware, virtual disk order and GRUB. Adding the missing SCSI boot device completed the migration.
- **[Moving from SDN experiments to VLANs](incidents/02-sdn.md).** Compared cluster definitions with runtime bridges and actual VM network attachments.

## Explore the design

| Perspective | Read next |
|---|---|
| Architecture | [System paths](architecture/README.md) · [Five decision records](architecture/decisions.md) · [Nine diagrams](diagrams/README.md) |
| Platform | [Compute](compute/README.md) · [Network](network/README.md) · [Firewall methodology](network/firewall.md) · [Storage](storage/README.md) |
| Services | [Identity](identity/README.md) · [Applications](services/README.md) · [Monitoring](observability/README.md) |
| Operations | [Recovery](disaster-recovery/README.md) · [Automation](automation/README.md) · [Security](security/README.md) · [Roadmap](roadmap.md) |

This is a personal learning environment. The public edition uses role aliases and selected examples. Its scope is architecture and engineering practice. Operational status, detailed access rules and private runbooks are outside this edition.

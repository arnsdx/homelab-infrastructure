# Linux and application services

[Dependencies](../diagrams/08-services.md) · [Guest inventory](../inventory/README.md)

| Workload | Platform | Direct evidence |
|---|---|---|
| Monitor | Debian 13 | Zabbix Server, nginx, PHP-FPM, PostgreSQL, SNMP and Bridge Adapter |
| Containers | Debian 13 | Docker CE, containerd, overlayfs, two Compose projects and two running containers |
| GitLab | Ubuntu 24.04 LTS | GitLab CE, Gitaly, Workhorse, nginx, PostgreSQL and Redis processes |
| Linux lab and Jump | Debian 13 | SSH, cron, QEMU guest agent and ext4 roots |
| Runner VM | Debian 13 | OS identified via QEMU guest agent. CI enrollment is outside the inventory |

## Application and data placement

Two guests illustrate why device count alone cannot describe persistence. On Monitor, the PostgreSQL data directory resolves to a separate filesystem. On GitLab, the additional mount contains the software installation while the application data path resolves to the root filesystem. A recovery plan has to follow each actual data path.

The container host combines Docker Compose with systemd project units. Linux maintenance observations include periodic APT, trim and log rotation timers. A timer listing establishes scheduling. Completion requires an independent job result.

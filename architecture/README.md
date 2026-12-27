# Following a workload through the lab

[Overview](../README.md) · [Decisions](decisions.md) · [System diagram](../diagrams/01-overview.md)

## A monitoring request

A client resolves the monitoring service through the gateway resolver. The address belongs to Services. OPNsense routes between the client and service VLANs. Inside the VM, nginx sends PHP requests to PHP-FPM over a local socket. The Zabbix server stores telemetry in PostgreSQL on a separate guest volume.

This path gives four distinct checkpoints for diagnosis. Compare the DNS answer with the service record, verify the routed service path, check the web process and finally confirm that the application sees its database. Each check answers a different question.

## A directory lookup

The AD domain publishes both controllers as LDAP, Kerberos and global catalog endpoints. The PVE cluster has an AD realm. For identity work I compare DNS service records, the active directory objects and the guest OS identity before reasoning about a particular VM. [Directory evidence](../identity/README.md)

## A VM migration

Before moving a workload, identify its firmware, first boot device, disk controller and mount dependencies. The target needs the appropriate VLAN and storage class. The [Linux migration case](../incidents/03-boot.md) illustrates the difference between attaching a disk and making it eligible for boot.

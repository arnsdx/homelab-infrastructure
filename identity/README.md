# Directory services and DNS

[Identity diagram](../diagrams/05-identity.md) · [Replacement case](../incidents/01-directory.md)

The lab uses one forest, one domain and one site. Domain and forest functional levels are Windows Server 2016. The two DCs run Windows Server 2022 and 2025. Both provide DNS, Kerberos and global catalog. Directory and forest locator zones are AD-integrated with secure dynamic updates.

## Controller replacement checks

1. Correlate computer objects, DNS records and guest adapter identity to distinguish the replacement machine from an earlier VM label.
2. Check all five FSMO role assignments and GC status independently of guest OS version.
3. Compare inbound replication results in both directions for domain, configuration, schema, DomainDnsZones and ForestDnsZones.
4. Normalize timestamps to UTC before comparing partners. Resolve LDAP, Kerberos and GC service records from a directory DNS server.

At inventory time the last inbound attempts succeeded for all five contexts on both DCs. The directory published both controllers for the three discovery queries.

## Group Policy

The inventory returned 11 OUs and seven GPOs. Domain defaults, controller defaults and audit settings, general and server baselines and remote desktop policies were identified by names and direct links. Effective settings depend on inheritance and filtering. Policy names alone do not prove application.

The PVE AD realm and scheduled synchronization demonstrate directory integration. Enrollment records reference a certificate services host. The public review stops at registration evidence.

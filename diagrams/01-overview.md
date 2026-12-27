# 01 · Lab topology

[Atlas](README.md) · [Engineering notes](../architecture/README.md)

```mermaid
flowchart TB
  AP["OpenWrt AP and SMB"] ---|Three VLANs| LAN["Switched network"]
  CORE["Allied Telesis AR-G580"] ---|Core role| LAN
  LAN --- EDGE["OPNsense gateway"]
  EDGE --- M["Management"]
  EDGE --- S["Services"]
  EDGE --- L["Lab"]
  EDGE --- P["Perimeter"]
  M --- C["PVE cluster · two nodes"]
  S --- D["AD DS and DNS"]
  S --- Z["Zabbix and PostgreSQL"]
  S --- J["Jump"]
  P --- J
  L --- G["GitLab and Linux practice"]
  C --- R["Host-local VM storage"]
  C --- B["Scheduled image backups"]
```

Logical adjacency and hosting only. The detailed network view includes Development, Infrastructure and the switching boundary.

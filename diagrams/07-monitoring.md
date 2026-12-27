# 07 · Monitoring components

[Atlas](README.md) · [Engineering notes](../observability/README.md)

```mermaid
flowchart TB
  WEB["nginx"] -->|FastCGI| PHP["PHP-FPM"]
  S["Monitoring VM"] --- WEB
  S --- Z["Zabbix Server"]
  S --- B["Bridge Adapter"]
  Z --- DB["PostgreSQL 17"]
  Z -->|Passive source configured| A["Agent 2 endpoints"]
  Z -.-> D["Directory checks"]
  T["SNMP discovery template"] -.-> M["MD status items"]
```

Dotted paths refer to operator-reported checks or implementation material. They do not assert completed polling or notification delivery.

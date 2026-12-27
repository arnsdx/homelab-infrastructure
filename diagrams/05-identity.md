# 05 · Directory replication and DNS

[Atlas](README.md) · [Engineering notes](../identity/README.md)

```mermaid
flowchart TB
  D["One forest and domain"] --- S["Single AD site"]
  S --- A["DC-A · Server 2022 · DNS · GC"]
  S --- B["DC-B · Server 2025 · DNS · GC"]
  A <-->|Five naming contexts| B
  A -->|Forwarding| E["Gateway DNS"]
  B -->|Forwarding| E
  C["Clients"] -->|DNS| E
  P["Proxmox"] -->|AD realm| D
```

Directory replication, client DNS and the PVE realm represent separate dependencies.

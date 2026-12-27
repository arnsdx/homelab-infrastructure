# 08 · Service dependencies

[Atlas](README.md) · [Engineering notes](../services/README.md)

```mermaid
flowchart LR
  P["PVE"] -->|AD realm| AD["Directory and DNS"]
  P -->|CIFS media| AP["OpenWrt"]
  AD -->|DNS forwarder| E["EDGE"]
  N["Monitor nginx"] -->|FastCGI| PHP["PHP-FPM"]
  Z["Zabbix Server"] --- PG["Local PostgreSQL"]
  G["GitLab CE"] --- DB["Bundled PostgreSQL and Redis"]
  G --- W["Workhorse and nginx"]
  RN["Runner-labelled VM"] -.->|Enrollment unknown| G
  DO["Docker Engine"] --- CO["Two Compose projects"]
```

Groups show independent observed relationships. No central reverse-proxy upstream or CI execution is implied. The dotted relationship is a verification question.

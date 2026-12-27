# 01 · Общая топология лаборатории

[Все схемы](README.md) · [Подробное описание](../architecture/README.md)

```mermaid
flowchart TB
  AP["OpenWrt · точка доступа и SMB"] ---|Три VLAN| LAN["Сеть коммутации"]
  CORE["Allied Telesis AR-G580"] ---|Ядро| LAN
  LAN --- EDGE["Шлюз OPNsense"]
  EDGE --- M["Management"]
  EDGE --- S["Services"]
  EDGE --- L["Lab"]
  EDGE --- P["Perimeter"]
  M --- C["Кластер PVE · два узла"]
  S --- D["AD DS и DNS"]
  S --- Z["Zabbix и PostgreSQL"]
  S --- J["Jump"]
  P --- J
  L --- G["GitLab и практика Linux"]
  C --- R["Локальные хранилища ВМ"]
  C --- B["Копирование ВМ по расписанию"]
```

Показаны логические связи между сетями и размещение сервисов. Зоны Development и Infrastructure вынесены на [сетевую схему](02-network.md).

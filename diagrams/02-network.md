# 02 · Физические интерфейсы и логические сети

[Все схемы](README.md) · [Подробное описание](../network/README.md)

```mermaid
flowchart TB
  WAN["Основной маршрут PPPoE"] --- E["EDGE"]
  E --- A["Интерфейс Access"]
  E --- C["Интерфейс Compute"]
  A --- T["Wired · Wireless · IoT"]
  T --- AP["Канал AP с тегами VLAN"]
  AP --- W["Общий Wi-Fi · два радиомодуля"]
  AP --- I["Wi-Fi для IoT · один радиомодуль"]
  AP --- H["Порты LAN"]
  C --- M["Management"]
  C --- V["Services · Lab · Perimeter"]
  C --- X["Development · Infrastructure"]
  M --- HA["Сетевой интерфейс HV-A"]
  M --- HB["Сетевой интерфейс HV-B"]
  V --- HB
  V ---|Services| HA
  SW["Allied Telesis AR-G580"] ---|Ядро| LAN["Сеть коммутации"]
  LAN -.-> A
  LAN -.-> C
```

Сплошные линии отражают назначение устройств и конфигурацию интерфейсов VLAN. Модель ядра подтвердил владелец. Пунктиром показан участок коммутации, где точное соответствие физических портов не установлено.

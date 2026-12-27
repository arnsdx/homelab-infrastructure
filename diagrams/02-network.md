# 02 · Physical interfaces and logical paths

[Atlas](README.md) · [Engineering notes](../network/README.md)

```mermaid
flowchart TB
  WAN["PPPoE default route"] --- E["EDGE"]
  E --- A["Access parent"]
  E --- C["Compute parent"]
  A --- T["Wired · Wireless · IoT"]
  T --- AP["AP tagged uplink configuration"]
  AP --- W["Common WLAN · two radios"]
  AP --- I["IoT WLAN · one radio"]
  AP --- H["Wired LAN ports"]
  C --- M["Management"]
  C --- V["Services · Lab · Perimeter"]
  C --- X["Development · Infrastructure"]
  M --- HA["HV-A uplink"]
  M --- HB["HV-B uplink"]
  V --- HB
  V ---|Services| HA
  SW["Allied Telesis AR-G580"] ---|Core role| LAN["Switched network"]
  LAN -.-> A
  LAN -.-> C
```

Solid lines show reported roles, interface configuration or matching VLAN endpoints. The operator confirmed the core model. Dotted lines mark the switching boundary. Port assignments and physical patching are outside the public scope.

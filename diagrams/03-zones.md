# 03 · Zone interactions

[Atlas](README.md) · [Engineering notes](../network/README.md)

```mermaid
flowchart LR
  A["Access VLANs"] --- E["OPNsense"]
  E --- M["Hypervisor management"]
  E --- S["Services"]
  E --- L["Lab and development"]
  E --- I["Infrastructure"]
  E --- P["Perimeter"]
  L -->|Directory DNS| D["Domain controllers"]
  S --- D
  S -->|Selected monitoring flows| M
```

Lines show routed adjacency. Arrows are selected policy examples. This view does not specify complete permissions.

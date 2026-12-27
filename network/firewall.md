# Interpreting OPNsense policy

[Network](README.md) · [Security scope](../security/README.md)

The review used the Legacy interface lists and the newer Rules view. The latter also displays inherited and generated entries. To avoid double counting, the inventory grouped locally defined interface entries separately from floating rules and translation.

| Question | Evidence used | Example |
|---|---|---|
| Where does a connection begin? | Ingress VLAN, source role and destination | A Lab client requests directory DNS |
| Which rule can decide first? | Floating and interface order, first-match flags | Monitoring traffic has a shared rule |
| Is the next hop selected explicitly? | Gateway field and destination group | A subset of outbound traffic follows policy routing |
| Does translation apply? | Source and destination NAT views | Manual outbound translation and perimeter publication |
| Did the application respond? | Separate client and server evidence | A mounted SMB filesystem confirms a working file-access path at observation time |

A new connection in the opposite direction needs its own review. A successful response within an existing session does not demonstrate the same policy for new connections in reverse. Exact permissions, endpoints and translation targets are kept private. See the [OPNsense rule processing guide](https://docs.opnsense.org/manual/firewall.html#processing-order).

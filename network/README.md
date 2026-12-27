# Physical and virtual networking

[Network diagram](../diagrams/02-network.md) · [Zone interactions](../diagrams/03-zones.md) · [Policy analysis](firewall.md)

OPNsense provides inter-VLAN routing. The Allied Telesis core connects the switching environment. The OpenWrt access point bridges wireless traffic into tagged networks and provides SMB access. The diagram shows logical adjacency. Exact switch patching is outside the public scope.

| Gateway parent | Zones | Function |
|---|---|---|
| Access | Wired, Wireless, IoT | Wired clients, shared wireless access and connected devices |
| Compute | Management, Services, Lab, Development, Infrastructure, Perimeter | Hypervisors, server applications, experiments and edge integrations |

## Address assignment and discovery

Unbound is configured on the nine VLANs. Dnsmasq has IPv4 ranges on seven. The gateway holds conditional DNS forwarding entries for the internal AD namespace. The directory controllers publish service records for LDAP, Kerberos and global catalog discovery.

## Guest networking

One host uses bridge VLAN filtering and the other exposes per-tag bridges. Running guest attachments reference VLAN tags. The cluster also contains definitions from a previous SDN experiment with two VXLAN zones and one Simple zone. Runtime inspection and the operator account identify VLANs as the current design.

For an application issue, correlate the source NIC, guest tag, bridge, gateway route and service listener. The [SDN case](../incidents/02-sdn.md) demonstrates why a successful ping is only one part of that trace.

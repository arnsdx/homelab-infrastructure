# Architecture decision records

[Architecture](README.md) · [Next experiments](../roadmap.md)

These are retrospective assessments of implemented choices. The first two include operator-confirmed intent. Alternatives and follow-up checks describe engineering trade-offs.

## ADR 01 · Assign workloads by resource profile

**Decision.** Manage two hosts with PVE and Corosync. Use the smaller system for lighter services and the larger for memory-intensive labs. Place one DC on each host.

**Trade-off.** A shared inventory simplifies operations compared with separate hosts. Resource-aware placement adds a planning step to migrations. A simulator can exceed the smaller host's physical memory by itself. Verify guest requirements, storage access, administrative paths and quorum before planned maintenance.

## ADR 02 · Use VLANs for the active network

**Decision.** Route separate wireless, service, management and practice networks through OPNsense. Tagged uplinks carry multiple segments.

**Trade-off.** Dedicated ports would simplify tracing at the expense of port count. VXLAN was explored for overlays. VLANs meet the current scope with fewer encapsulation and MTU dependencies. Review policy at each trust boundary and validate the application protocol after a network change.

## ADR 03 · Integrate DNS with the directory

**Decision.** Both controllers run AD-integrated DNS and the global catalog. The domain and locator zones use secure dynamic updates.

**Trade-off.** This distributes discovery records through existing directory replication. Separate authoritative servers would require a distinct update and delegation model. Check locator records, time and every replicated naming context after controller changes.

## ADR 04 · Split system and application data

**Decision.** Give the monitoring guest an independent database mount. Boot storage uses NVMe LVM. Its data disk uses an MD-backed directory.

**Trade-off.** Capacity can grow per volume. A single disk would have fewer mount dependencies. Both volumes must be accounted for during migration and recovery. Verify application reads after the database mount is available.

## ADR 05 · Co-locate the monitoring stack

**Decision.** Keep Zabbix, PHP-FPM, nginx, Bridge Adapter and PostgreSQL on one VM. Use endpoint agents and evaluate SNMP for array discovery.

**Trade-off.** Local sockets and loopback connections reduce the number of network dependencies. A separate database would allow independent resource allocation. Track database growth and collection freshness separately from the web process.

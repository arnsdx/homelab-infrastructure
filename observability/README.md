# Monitoring and discovery

[Stack diagram](../diagrams/07-monitoring.md) · [Mobile investigation](../incidents/05-mobile.md)

Zabbix 8 runs with a PostgreSQL backend. Its web tier uses nginx and PHP-FPM. The Bridge Adapter runs on the same VM. Agent 2 runs on the hypervisors, both DCs and the container host. The monitoring VM uses the classic agent.

## Evidence by layer

| Layer | Observed signal | Validation question |
|---|---|---|
| Host | Agent process and passive server setting | Is the most recent item within the expected interval? |
| Directory | Custom agent parameters on both DCs | Does each partition have a recent success in each direction? |
| Storage | MD state and a local SNMP discovery implementation | Does every discovered device have an item and trigger? |
| Delivery | Bridge Adapter process | Can a test recipient complete authorization and receive a notification? |

The local SNMP template uses discovery to create an array status item and trigger per discovered device. This is implementation evidence. Template assignment and delivery require separate server-side evidence. The inventory did not generate alerts.

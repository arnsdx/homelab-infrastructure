# Backup design and recovery validation

[Recovery diagram](../diagrams/09-recovery.md) · [Storage layout](../storage/README.md)

The observed PVE job uses scheduled vzdump in suspend mode for selected guests. Images are written to an ext4 archive directory with generation-based retention. The inventory correlated scheduler selection, archive dates and per-guest task completion markers.

| Evidence | What it establishes |
|---|---|
| Job selection | Which VMs the scheduler intends to process |
| Disk settings | Which attached volumes are eligible for inclusion |
| Archive metadata and completion marker | A file and recorded completion for a particular run |
| Isolated restore and application read | Whether the selected recovery point can serve its intended purpose |

## Proposed recovery exercise

The following steps are design criteria. No restore was performed during inventory.

1. Choose a disposable recovery target and isolate its network and notifications.
2. Map firmware, boot controller and every required disk to available storage.
3. Confirm that the guest boots and mounts the intended volumes. For a database workload, verify a known record at the selected recovery point.
4. For directory recovery, use supported [Microsoft forest recovery procedures](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-backing-up-system-state). Validate discovery, SYSVOL and replication separately.
5. Record the age of recovered data and the elapsed recovery time as different measurements.

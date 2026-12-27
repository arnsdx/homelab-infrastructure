# Correlating array state with VM storage

[Case index](README.md) · [Engineering context](../storage/README.md)

## Problem

Earlier drive disconnects required an investigation of Linux MD storage.

## Symptoms

Member availability changed while the storage stack still presented a filesystem.

## Impact

The maintenance scope depended on which virtual disks used the filesystem.

## Diagnostics

Trace guest device, PVE storage entry, mount, MD layout and physical membership. Compare the configured member count with devices in sync.

## Hypotheses

Device health, cabling, power and controller behavior were considered. No original cause is asserted.

## Established facts

The lab uses MD-backed ext4 storage for virtual disks and a separate mirror for VM archives.

## Resolution

The operator reports historical recovery work. The original sequence was not recorded in sufficient detail to reproduce it.

## Last known state

The inventory mapped the block devices through to guest volumes and identified which applications use separate system and data disks.

## Lesson

A mounted filesystem alone cannot establish array redundancy.

## Prevention

Monitor membership and background operations. Retain private device history and the VM-to-storage dependency map.

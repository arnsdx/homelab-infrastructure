# A migrated SCSI disk was missing from boot order

[Case index](README.md) · [Current evidence](../compute/README.md)

**Operator-confirmed resolution**

## Problem

A Linux system was split across virtual disks. The guest could not boot correctly after migration.

## Symptoms

Firmware, GPT layout, GRUB recovery and disk ordering were investigated during boot failure.

## Impact

The migrating guest could not return to normal use until its boot path was restored. Exact downtime and guest identity are unknown.

## Diagnostics

The operator examined bootloader recovery and partitioning, then checked which devices the VM firmware was allowed to try.

## Hypotheses

Bootloader placement and firmware compatibility were considered. GPT alone does not determine the selected firmware.

## Established facts

The operator identified the missing SCSI disk in the VM boot order. No original VM configuration or boot transcript was supplied.

## Resolution

The operator corrected the boot selection and completed the migration. Intermediate bootloader commands are deliberately omitted.

## Last known state

Migration completed according to the operator. Current split-disk guests were not assumed to be the original system.

## Lesson

An attached virtual disk and an eligible firmware boot device are different facts. A correct filesystem can still be unreachable at boot.

## Prevention

Record controller, firmware, boot entries, partition roles and mount dependencies before moving data. Validate a cold boot and application reads in an approved test window.

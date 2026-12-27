# Validating a controller replacement

[Case index](README.md) · [Engineering context](../identity/README.md)

## Problem

Replication results differed across naming contexts during an earlier controller transition.

## Symptoms

Some partitions reported success while others reported errors. DNS diagnostics were inconsistent with the individual names tested.

## Impact

A single partner summary could conceal different replication outcomes.

## Diagnostics

Compare partner metadata and per-context inbound results. Check DNS service records separately and normalize partner timestamps to UTC.

## Hypotheses

Service discovery, transport and time were considered. The original cause was not established.

## Established facts

The replacement controller runs Windows Server 2025. Directory records, guest identity and virtual NIC matching agreed.

## Resolution

The operator retired the affected controller and deployed the replacement.

## Last known state

Both partners reported successful last inbound attempts on all five naming contexts at the December inventory.

## Lesson

A successful lookup of one name answers a narrower question than partner discovery and replication.

## Prevention

Retain both the result code and age of the last success for each direction and partition.

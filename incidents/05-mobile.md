# Investigating mobile authorization

[Case index](README.md) · [Engineering context](../observability/README.md)

## Problem

Mobile authorization was intermittent following a Zabbix version transition.

## Symptoms

Reported outcomes included `INVALID_ARGUMENT` and `ZBXAPI_VALIDATE_FAILED`.

## Impact

Some mobile sign-in attempts failed. The evidence did not quantify notification delivery.

## Diagnostics

Compare adapter configuration, API validation, request proof handling and connection conditions across attempts.

## Hypotheses

Request validation, timing and intermediary behavior were considered independently.

## Established facts

The Zabbix server and Bridge Adapter were observed running. Service status alone cannot validate a mobile session.

## Resolution

The historical account did not establish a reproducible corrective change.

## Last known state

The case records diagnostic scope. No mobile authorization test was performed during inventory.

## Lesson

Login, renewal and notification receipt require separate observations.

## Prevention

Correlate timestamps and error categories while excluding credentials and sensitive request headers.

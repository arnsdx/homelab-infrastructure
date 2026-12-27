# Application reachability during an SDN transition

[Case index](README.md) · [Engineering context](../network/README.md)

## Problem

A Proxmox upgrade coincided with inconsistent SDN application across nodes.

## Symptoms

ICMP worked while selected applications were unreachable.

## Impact

Reachability depended on the service and path under test.

## Diagnostics

Compare cluster definitions, node-local links, guest attachments and listener state. Track the application protocol separately from ICMP.

## Hypotheses

MTU, applied network state and policy were plausible candidates. No historical trace isolated one of them.

## Established facts

The lab explored VXLAN and Simple zones. Current guest attachments use VLAN-tagged bridges.

## Resolution

The operator chose VLANs for active workloads. This design decision does not establish the original cause.

## Last known state

The guest inventory and node bridge views agree on tagged attachments for running VMs.

## Lesson

A declared VNet and a service response are evidence from different layers.

## Prevention

Capture interface state and a small set of expected service responses before and after maintenance.

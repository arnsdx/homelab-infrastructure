# Security and evidence handling

[Network policy method](../network/firewall.md) · [Local checks](../automation/README.md)

Role names preserve the relationships between systems while removing endpoint identifiers. The published diagrams summarize dependencies. They omit firewall exports, exact administrative paths, translation targets, account information and credentials.

Inventory used existing management sessions and read-only views. SSH host identity checks remained enabled. Where a management session could not be established, the inventory records the narrower evidence available from the hypervisor or directory.

Before publishing, review file contents, Git metadata and diagrams. Run both a working-tree secret scan and a history scan. Keep private operational records and public documentation in separate repositories.

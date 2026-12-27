# Automation and verification

[Overview](../README.md) · [Offline checker](check.py)

The environment combines PVE scheduling for VM images and directory synchronization, Linux maintenance timers and systemd-managed Compose projects. GitLab CI/CD is a planned learning exercise.

## Documentation checks

From the repository root, run the standard-library Python checker and inspect the staged diff. It validates links with exact path casing, diagram fences, guest totals and case structure. Use a Mermaid preview for layout.

```sh
python automation/check.py
git diff --cached --check
gitleaks dir --redact --no-banner .
gitleaks git --redact --no-banner --log-opts="--all" .
```

The first Gitleaks command checks the working tree. The second requires a commit and scans history. Review findings and the actual diff before sharing.

# Security

- **Secrets never enter a repository.** Use the platform's secret store; rotate
  anything that leaks, then remove it from history.
- **Dependencies:** automated update pull requests weekly; review changelogs
  before merging major versions.
- **Untrusted input:** parse YAML with `safe_load`; never `eval`; treat file
  paths from users as untrusted.
- **Least privilege:** CI tokens scoped to the repository; no long-lived
  personal tokens in automation.
- **Disclosure:** security@continuummeridian.com; acknowledge within three
  working days; credit reporters who wish it.

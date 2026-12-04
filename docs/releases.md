# Releases and versioning

- Semantic Versioning. Before 1.0, minor versions may break the API; we say
  so in the changelog.
- The changelog is written for users: what changed and what they need to do.
- Release steps: update `CHANGELOG.md` and the version in one commit, tag
  `vX.Y.Z`, publish release notes from the changelog entry.
- New finding or error codes are additive; codes are never reused with a
  different meaning.

# Repository security hygiene

The security hygiene workflow checks tracked text files for selected high-confidence secret patterns on pushes, pull requests and a weekly schedule. It reports paths and finding categories, never matched values. Dependabot monitors GitHub Actions dependencies. The new workflow uses read-only permissions, a commit-pinned checkout action and disables persisted checkout credentials.

Limitations: this is a heuristic check of the current tracked text tree, not a complete secret scanner, DLP system, malware scan, historical scan or publication approval. Binary documents, large files and symlinks are not scanned and are reported as skipped. A failed post-push check cannot undo public exposure. Review all content locally before committing to a public repository.

Enable native GitHub secret scanning and push protection in repository Settings > Security (where available), review security alerts, and configure branch protection/rulesets for the default branch with required checks. These settings are not enabled by this workflow. Review and rotate any exposed credential promptly; removing it from the current tree does not remove historical exposure. Do not put sensitive or classified data in public repositories.

Review dependency updates before merging. Existing workflows require their own permissions and supply-chain review; this workflow does not change them.

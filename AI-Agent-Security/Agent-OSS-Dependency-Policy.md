# Agent OSS Dependency Policy

## Agentic software supply chain security

- **Source:** [harinee/agent-oss-dependency-policy](https://github.com/harinee/agent-oss-dependency-policy)
- **Type:** Open-source policy guidance and package-manager configuration examples (MIT license).
- **Scope:** Dependency selection and installation by AI coding agents, including package identity, release age, install scripts, immutable references, MCP servers and extensions.
- **Default thresholds:** Three-day package release cooldown; seven-day tool cooldown; 90-day minimum package-age review threshold; 24-month staleness threshold.
- **Decision model:** NOTE, ASK and BLOCK.
- **Evidence status:** The upstream README reports no completed agent evaluations. Instruction-level guidance is not mandatory enforcement; package-manager settings provide limited independent enforcement. This is not a substitute for SCA, SBOM, sandboxing or human review.

## Primary documentation

- [Policy and setup](https://github.com/harinee/agent-oss-dependency-policy)
- [Threat coverage](https://github.com/harinee/agent-oss-dependency-policy/blob/main/docs/threat-coverage.md)
- [Limitations](https://github.com/harinee/agent-oss-dependency-policy/blob/main/docs/limitations.md)

## Reference

harinee. (n.d.). *Agent OSS dependency policy* [Computer software]. GitHub. https://github.com/harinee/agent-oss-dependency-policy

Reviewed 2026-12-04. External reference only; no upstream policy files are reproduced or installed.

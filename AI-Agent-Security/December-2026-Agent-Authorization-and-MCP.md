# Agent authorization, identity and MCP security - December 2026

Last reviewed: 2027-01-01

Companion to [AI Agent Identity, Authorization and Accountability](AI-Agent-Identity-Authorization-and-Accountability.md).

| Source | Type / date | Contribution and limits |
| --- | --- | --- |
| [AgentGuard: Authenticated delegation and just-in-time policy synthesis for securing LLM agents](https://arxiv.org/abs/2612.36688) | arXiv preprint; December 2026 | Separates authenticated identity from action-level authorization enforced outside the model. Results are benchmark-bound; independently assess authorization policy correctness, latency and failure handling. |
| [Syed, A. M. (2026, December 4). Security considerations for Model Context Protocol (MCP) implementations in AI agent systems](https://datatracker.ietf.org/doc/html/draft-mohiuddin-mcp-security-considerations-01) | Individual Internet-Draft, work in progress; not IETF-endorsed or an RFC | Useful input for defensive tool boundary validation, least privilege, monitoring and protocol composition review. Track revision and eventual status. |
| [Agent authenticator: Hardware-bound, origin-bound authentication for AI agents](https://datatracker.ietf.org/doc/draft-ganesan-agent-authenticator/) | Individual Internet-Draft, work in progress; December 2026 | Proposes agent credentials with stronger origin and execution-environment binding and auditable authorization. Hardware authentication cannot establish user intent or action approval by itself. |

## Suggested controls

Bind each action to the delegating principal, purpose, tool, resource, privilege, expiry and approval evidence. Enforce authorization at the actual effect boundary independently of model outputs. Deny on missing or invalid authority, retain tamper-evident records, and test revocation, isolation and least-privilege behavior. These are editorial recommendations, not a claim of compliance with a finalized specification.

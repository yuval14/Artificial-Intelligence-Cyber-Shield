# OWASP AI Security

[AI Cyber Shield](README.md) · [Knowledge map](Knowledge-Map.md) · [AI security frameworks](Frameworks/AI-Security-Frameworks.md)

Use this directory to select OWASP guidance for an AI security review. Each entry links to the official publication or project page. For a reproducible assessment, record the edition or revision date alongside each requirement and risk identifier.

[Standards and verification](#standards-and-verification) · [Risk lists](#risk-lists) · [Agent security and governance](#agent-security-and-governance) · [Security evaluation and incident response](#security-evaluation-and-incident-response) · [Data security](#data-security) · [Governance and threat assessment](#governance-and-threat-assessment) · [Implementation cheat sheets](#implementation-cheat-sheets) · [Research and project documentation](#research-and-project-documentation) · [Security solution landscapes](#security-solution-landscapes) · [Earlier editions](#earlier-editions)

## Standards and verification

| Resource | When to use it |
| --- | --- |
| [OWASP AI Exchange](https://owaspai.org/) | Map threats to controls across the AI lifecycle. |
| [Artificial Intelligence Security Verification Standard (AISVS)](https://owasp.org/projects/artificial-intelligence-security-verification-standard-aisvs-docs) | Define verifiable security requirements and the evidence needed for acceptance. |
| [AI Testing Guide (AITG)](https://owasp.org/projects/ai-testing-guide) | Plan tests of security and wider trustworthiness properties. |
| [Agent Control Standard (ACS)](https://genai.owasp.org/resource/agent-control-standard-acs/) | Specify which agent actions must be authorized and controlled at runtime. |
| [GenAI Security Industry Framework Crosswalk](https://genai.owasp.org/resource/genai-security-industry-framework-crosswalk/) | Compare coverage across frameworks before reusing audit evidence. |
| [AIUC-1 Crosswalk for the OWASP Top 10 for Agentic Applications](https://genai.owasp.org/resource/aiuc-1-crosswalks-owasp-top-10-for-agentic-applications/) | Trace agent risks to AIUC-1 requirements and identify risks that need additional evidence. |

## Version and revision review - December 20, 2026

The [official AISVS repository](https://github.com/OWASP/AISVS) identifies [1.01](https://github.com/OWASP/AISVS/tree/main/1.01/en) as the stable release and [1.02-dev](https://github.com/OWASP/AISVS/tree/main/1.02-dev/en) as the active development draft. The project landing page may lag the repository. Do not describe draft requirements as a published stable standard; include the version and, for development material, the exact commit used in an assessment.

| Resource and status | Substantive change reviewed | Assessment implication |
| --- | --- | --- |
| AISVS 1.02-dev, December 17-19; development draft | Chat-template integrity and rendering; reviewed model-repository code execution; shared-destination response authorization; output checks before streamed chunks are delivered; explicit verification that manual shutdown halts inference and outputs | Review the draft delta separately from stable 1.01 compliance; test enforcement rather than documenting a policy alone |
| AI Agent Security Cheat Sheet, December 18; living guidance | Authorization for every agent-memory read and write, scoped to the authenticated principal, user and session | Test cross-user and cross-session denial for both read and write paths |
| MCP Security Cheat Sheet, December 18; living guidance | SSRF destination checks include redirects and resolved IP addresses | Validate each redirected destination and resolved address before connecting; do not rely on the original hostname alone |

Revision evidence: [AISVS chat templates](https://github.com/OWASP/AISVS/commit/1242750f64c550b36ff3c7f642a786c92a1881d0), [model-repository execution](https://github.com/OWASP/AISVS/commit/be7386909161034a6d7a1eae818a5a5431c180cf), [shutdown verification](https://github.com/OWASP/AISVS/commit/ab92ceb494edf9ac16fa7a78d7c16fdf255697bc), [streamed output](https://github.com/OWASP/AISVS/commit/d121f6c05ea507a5fb633d6f4810ac5bab72b05d), [memory authorization](https://github.com/OWASP/CheatSheetSeries/commit/8d7da8286b98b3f3b4a7fa4f83ec1e00196463ae), and [MCP SSRF validation](https://github.com/OWASP/CheatSheetSeries/commit/46540f9d38947b84fa60be04375cbc4b8313719f).

These are community standards-development and implementation-guidance updates, not peer-reviewed empirical evidence that a deployment is secure.

## Risk lists

Choose the list that matches the component under review. An agent using an LLM and an MCP server can span three lists. Track coverage for each component separately.

| Resource | Scope |
| --- | --- |
| [Top 10 for LLM Applications 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/) | Applications that process model inputs and outputs. |
| [Top 10 for Agentic Applications 2026](https://genai.owasp.org/top-10-for-agentic-applications-2026/) | Autonomous decisions, delegated authority and interactions among agents. |
| [Machine Learning Security Top Ten](https://owasp.org/projects/machine-learning-security-top-ten) | Risks to training data, models and ML pipelines. |
| [MCP Top 10](https://owasp.org/projects/mcp-top-10) | Trust boundaries and permissions in Model Context Protocol integrations. |
| [Agentic Skills Top 10](https://owasp.org/projects/agentic-skills-top-10) | Review risks introduced by installing, updating and running agent skills. |
| [Top 10 Neocloud & AI Data Center Security Risks](https://owasp.org/projects/top-10-neocloud-and-ai-data-center-security-risks) | Review shared accelerators, networks, storage and tenant isolation in AI infrastructure. |

## Agent security and governance

| Resource | Review question |
| --- | --- |
| [Securing Agentic Applications V2](https://genai.owasp.org/resource/securing-agentic-applications-v2/) | How are controls applied from design through deployment and operation? |
| [A Practical Guide for Secure MCP Server Development](https://genai.owasp.org/resource/a-practical-guide-for-secure-mcp-server-development/) | How does the server restrict access to tools and resources? |
| [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) | Which implementation checks should developers perform before release? |
| [State of Agentic AI Security and Governance 2.01](https://genai.owasp.org/resource/state-of-agentic-ai-security-and-governance/) | Which governance gaps warrant review by security and risk owners? |
| [Agentic AI - Threats and Mitigations](https://genai.owasp.org/resource/agentic-ai-threats-and-mitigations/) | Which controls address risks arising from memory, delegated tasks and tool use? |
| [Multi-Agentic System Threat Modeling Guide v1.0](https://genai.owasp.org/resource/multi-agentic-system-threat-modeling-guide-v1-0/) | Where do trust boundaries shift when one agent hands work to another? |
| [Agent Name Service (ANS) for Secure AI Agent Discovery v1.0](https://genai.owasp.org/resource/agent-name-service-ans-for-secure-al-agent-discovery-v1-0/) | How does the proposed discovery architecture bind an agent name to a verifiable identity? |
| [A Practical Guide for Securely Using Third-Party MCP Servers 1.0](https://genai.owasp.org/resource/cheatsheet-a-practical-guide-for-securely-using-third-party-mcp-servers-1-0/) | How should a client team assess an external MCP server before granting access? |

## Security evaluation and incident response

| Resource | Practical use |
| --- | --- |
| [GenAI Red Teaming Guide](https://genai.owasp.org/resource/genai-red-teaming-guide/) | Establish evaluation objectives, scope and responsibilities. |
| [GenAI Red Teaming Manual V1.0](https://genai.owasp.org/resource/genai-red-teaming-manual-version-1-0/) | Structure an authorized assessment and document findings for remediation. |
| [Vendor Evaluation Criteria for AI Red Teaming Providers & Tooling V1.0](https://genai.owasp.org/resource/owasp-vendor-evaluation-criteria-for-ai-red-teaming-providers-tooling-v1-0/) | Compare provider capabilities, methods and deliverables during procurement. |
| [GenAI Incident Response Guide V1.0](https://genai.owasp.org/resource/genai-incident-response-guide-1-0/) | Adapt incident response procedures to AI systems and their dependencies. |

## Data security

Start with the risk overview, then select the part of the implementation series that covers the data flow under review.

| Resource | Focus |
| --- | --- |
| [GenAI Data Security Risks & Mitigations 2026](https://genai.owasp.org/resource/owasp-genai-data-security-risks-mitigations-2026/) | Identify data exposure risks and select safeguards. |
| [GenAI Data Security Best Practices v2 - Part 1](https://genai.owasp.org/resource/genai-data-security-best-practices-v2-part1/) | Establish an AI data security posture management program and measure coverage. |
| [GenAI Data Security Best Practices v2 - Part 2](https://genai.owasp.org/resource/genai-data-security-best-practices-v2-part2/) | Carry classification, lineage, retention and deletion rules across processing stages. |
| [GenAI Data Security Best Practices v2 - Part 3](https://genai.owasp.org/resource/genai-data-security-best-practices-v2-part-3/) | Secure training, fine-tuning, retrieval-augmented generation (RAG), embeddings, vector stores and memory. |
| [GenAI Data Security Best Practices v2 - Part 4](https://genai.owasp.org/resource/genai-data-security-best-practices-v2-0-part-4/) | Protect data shared among agents, tools, plugins, skills and MCP integrations. |

## Governance and threat assessment

Use the checklist to assign review responsibilities, then document the threats and controls relevant to each deployment.

| Resource | Practical use |
| --- | --- |
| [LLM Applications Cybersecurity and Governance Checklist v1.1](https://genai.owasp.org/resource/llm-applications-cybersecurity-and-governance-checklist-english/) | Coordinate security, privacy, legal and business reviews before adoption. |
| [LLM and Generative AI Security Center of Excellence Guide](https://genai.owasp.org/resource/llm-and-generative-ai-security-center-of-excellence-guide/) | Define the remit, staffing and responsibilities of an AI security team. |
| [Threat Defense COMPASS 1.0](https://genai.owasp.org/resource/owasp-genai-security-project-threat-defense-compass-1-0/) | Organize threats, vulnerabilities and safeguards in a common reference. |
| [Threat Defense COMPASS RunBook](https://genai.owasp.org/resource/owasp-genai-security-project-threat-defense-compass-runbook/) | Apply the COMPASS reference during a structured risk review. |

## Implementation cheat sheets

For a retrieval system, review both access to source documents and how the model handles instructions embedded in retrieved text.

| Resource | Practical use |
| --- | --- |
| [LLM Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) | Separate untrusted content from instructions and check proposed actions before execution. |
| [RAG Security](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html) | Preserve document permissions throughout ingestion, indexing and retrieval. |
| [MCP Security](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) | Review authentication, tool permissions and client-server trust boundaries. |
| [Secure AI Model Ops](https://cheatsheetseries.owasp.org/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.html) | Protect model artifacts and deployment pipelines from unauthorized changes. |
| [Secure Coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html) | Review generated changes, dependencies and access to development environments. |
| [AI-Powered Advertising Systems Security](https://cheatsheetseries.owasp.org/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.html) | Examine how campaign automation handles data access and spending authority. |
| [AML Sanctions AI Agent Payments](https://cheatsheetseries.owasp.org/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.html) | Assess screening, escalation and audit records for agent-initiated payments. |

## Research and project documentation

These project pages describe evolving methods. Record the specific revision used in an assessment.

| Resource | Practical use |
| --- | --- |
| [AI Vulnerability Scoring System (AIVSS)](https://owasp.org/projects/ai-vulnerability-scoring-system-aivss) | Review the proposed scoring method and document assumptions behind prioritization. |
| [Agentic Evidence](https://owasp.org/projects/agentic-evidence) | Plan how to reconstruct agent decisions, authorizations and tool calls during an investigation. |

## Security solution landscapes

The Q2 2026 reports describe categories and providers at a point in time. Validate product claims independently before procurement.

| Resource | Practical use |
| --- | --- |
| [Solutions Landscape - Red Teaming Taxonomy](https://genai.owasp.org/resource/solutions-landscape-red-teaming-taxonomy/) | Distinguish evaluation capabilities before comparing tools. |
| [AI and Agentic Red Teaming - Q2 2026](https://genai.owasp.org/resource/ai-security-solutions-landscape-for-ai-and-agentic-red-teaming-q2-2026/) | Compare coverage of model, application and agent evaluations. |
| [Agentic AI - Q2 2026](https://genai.owasp.org/resource/ai-security-solutions-landscape-for-agentic-ai-q2-2026/) | Map controls to agent development, deployment and runtime monitoring. |
| [LLM and GenAI Apps - Q2 2026](https://genai.owasp.org/resource/al-security-solutions-landscape-for-llm-and-gen-al-apps-q2-2026/) | Identify relevant control categories for an LLM application stack. |

## Earlier editions

Use these editions to interpret older assessments. The current references appear above.

| Resource | Practical use |
| --- | --- |
| [Top 10 for LLM Applications 2025](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/) | Resolve 2025 risk identifiers before comparing them with the 2026 list. |
| [Securing Agentic Applications Guide 1.0](https://genai.owasp.org/resource/securing-agentic-applications-guide-1-0/) | Trace design decisions made before version 2. |
| [LLM and Gen AI Data Security Best Practices](https://genai.owasp.org/resource/llm-and-gen-ai-data-security-best-practices/) | Compare earlier data controls with the four-part v2 series. |

## Official collections

[GenAI Security Project](https://genai.owasp.org/) · [Resources Library](https://genai.owasp.org/resources/) · [AI Exchange](https://owaspai.org/) · [Cheat Sheet Series](https://cheatsheetseries.owasp.org/)

## References for revision review

OWASP Foundation. (2026). *Artificial Intelligence Security Verification Standard* (Version 1.02 development draft). Retrieved December 20, 2026, from https://github.com/OWASP/AISVS/tree/main/1.02-dev/en

OWASP Foundation. (n.d.). *AI agent security cheat sheet*. Retrieved December 20, 2026, from https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html

OWASP Foundation. (n.d.). *MCP security cheat sheet*. Retrieved December 20, 2026, from https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html

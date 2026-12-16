# OWASP AI Security

[AI Cyber Shield](README.md) · [Knowledge map](Knowledge-Map.md) · [AI security frameworks](Frameworks/AI-Security-Frameworks.md)

Use this directory to select OWASP guidance for an AI security review. Each entry links to the official publication or project page. For a reproducible assessment, record the edition or revision date alongside each requirement and risk identifier.

## Standards and verification

| Resource | When to use it |
| --- | --- |
| [OWASP AI Exchange](https://owaspai.org/) | Map threats to controls across the AI lifecycle. |
| [Artificial Intelligence Security Verification Standard (AISVS)](https://owasp.org/projects/artificial-intelligence-security-verification-standard-aisvs-docs) | Define verifiable security requirements and the evidence needed for acceptance. |
| [AI Testing Guide (AITG)](https://owasp.org/projects/ai-testing-guide) | Plan tests of security and wider trustworthiness properties. |
| [Agent Control Standard (ACS)](https://genai.owasp.org/resource/agent-control-standard-acs/) | Specify which agent actions must be authorized and controlled at runtime. |
| [GenAI Security Industry Framework Crosswalk](https://genai.owasp.org/resource/genai-security-industry-framework-crosswalk/) | Compare coverage across frameworks before reusing audit evidence. |

## Risk lists

Choose the list that matches the component under review. An agent using an LLM and an MCP server can span three lists. Track coverage for each component separately.

| Resource | Scope |
| --- | --- |
| [Top 10 for LLM Applications 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/) | Applications that process model inputs and outputs. |
| [Top 10 for Agentic Applications 2026](https://genai.owasp.org/top-10-for-agentic-applications-2026/) | Autonomous decisions, delegated authority and interactions among agents. |
| [Machine Learning Security Top Ten](https://owasp.org/projects/machine-learning-security-top-ten) | Risks to training data, models and ML pipelines. |
| [MCP Top 10](https://owasp.org/projects/mcp-top-10) | Trust boundaries and permissions in Model Context Protocol integrations. |

## Agent security and governance

| Resource | Review question |
| --- | --- |
| [Securing Agentic Applications V2](https://genai.owasp.org/resource/securing-agentic-applications-v2/) | How are controls applied from design through deployment and operation? |
| [A Practical Guide for Secure MCP Server Development](https://genai.owasp.org/resource/a-practical-guide-for-secure-mcp-server-development/) | How does the server restrict access to tools and resources? |
| [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) | Which implementation checks should developers perform before release? |
| [State of Agentic AI Security and Governance 2.01](https://genai.owasp.org/resource/state-of-agentic-ai-security-and-governance/) | Which governance gaps warrant review by security and risk owners? |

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

## Official collections

[GenAI Security Project](https://genai.owasp.org/) · [Resources Library](https://genai.owasp.org/resources/) · [AI Exchange](https://owaspai.org/) · [Cheat Sheet Series](https://cheatsheetseries.owasp.org/)

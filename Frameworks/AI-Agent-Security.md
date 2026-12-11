# AI Agent Security

[AI Control, Containment and Recursive Self-Improvement: multilingual literature](../AI-Control-Containment/README.md) - CAISI agent-containment guidance, KISA agentic Zero Trust, AISI monitorability research, METR control assessment and related sources.

## Oversight for autonomous AI R&D and recursive self-improvement

The [SaferAI *When AI Checks AI* research proposal (December 2026)](SaferAI-When-AI-Checks-AI-RSI-Governance.md) examines governance of AI research agents that improve their own or successor models. Its proposed sandboxed Action Gateway enforces risk-tiered permissions and independent inline monitoring, retaining human approval for successor-model creation and promotion. The architecture remains unimplemented and its five incident walkthroughs are theoretical.

This page lists frameworks, control patterns, and security principles for AI agents. The focus is on systems that can reason across steps, use tools, call APIs, retrieve data, maintain memory, delegate tasks, or perform actions in digital or physical environments.

## Framework comparison

| # | Vendor / organization | Framework / resource | Goal / function | Release date | Open source / public | Primary use |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | OWASP | Agentic AI Threats and Mitigations | Identify security risks unique to agentic AI systems | 2025 | Yes | Agent threat modeling and control design |
| 2 | OWASP | [Top 10 for LLM Applications](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/) | Address prompt injection, insecure output handling, sensitive information disclosure, and excessive agency | 2026 | Yes | LLM agent application security |
| 3 | Cloud Security Alliance | Agentic AI security and red teaming guidance | Address autonomy, identity, tool use, permissions, and multi-step risk | 2025 | Yes | Enterprise agent security and red teaming |
| 4 | Google | Secure AI Framework and Secure Agents | Secure AI systems, including agentic workflows, supply chain, monitoring, response, and trusted agent design | 2023, expanded 2026 | Yes | Secure architecture baseline |
| 5 | Microsoft | AI agent security guidance | Secure agent identity, tool use, data access, and human oversight | 2024 onwards | Yes | Enterprise agent deployment |
| 6 | NIST | AI RMF and GenAI Profile | Govern, map, measure, and manage agentic AI risks | 2023, 2024 | Yes | Risk governance for AI agents |
| 7 | MITRE | ATLAS | Map adversary behavior against AI systems and agent workflows | 2020 | Yes | Threat-informed agent defense |
| 8 | CISA, NSA, FBI, UK NCSC, and partners | Guidelines for Secure AI System Development | Secure design, development, deployment, and operation of AI systems | 2023 | Yes | Secure AI lifecycle controls |
| 9 | Model Context Protocol community | MCP security guidance and threat discussions | Secure tool connections, context exchange, and server-client trust boundaries | 2024 onwards | Public | MCP and tool ecosystem security |
| 10 | ETSI | Securing Artificial Intelligence reports and guidance | Address AI threats, data supply-chain risks, security testing, vulnerability disclosure, privacy, and mitigation strategies | 2019 onwards | Public standards and reports | AI system and agent security governance |
| 11 | UC Berkeley Center for Long-Term Cybersecurity | AgentWatch: Privacy and Security Evaluation for Browser-Based AI Agents | Evaluate browser-based AI agents against privacy and security scenarios, including data disclosure, ambiguous prompts, hallucination, prompt injection, and browser sandbox isolation | 2026 | Public report and open-source evaluation hub | Agent privacy and security testing |
| 12 | Research community | ASTRA, WASP, AI-Infra-Guard, and related agent benchmarks | Evaluate agent steerability, prompt-injection resilience, web-agent security, and multi-layer agent attacks | 2025 onwards | Yes / public research | Agentic AI security evaluation |
| 13 | Kexin Chu | [Layered Attack Surface Model (LASM)](Layered-Attack-Surface-Model-LASM.md) | Map agent threats by seven architectural layers and four temporal classes | 2026 | Public preprint | Cross-layer threat modeling, control placement, ABOM, and long-horizon evaluation |
| 14 | Institute for AI Policy and Strategy | Detecting Offensive Cyber Agents: A Detection-in-Depth Approach | Add agent identifiers, agent honeypots, AI-assisted alert triage, standardized agentic alerts, and provider/cloud threat exchange | 2026 | Public research | Detection and disruption of hostile autonomous cyber agents |
| 15 | AAF reference implementation | [Accountable Agents Framework](https://github.com/dazzaji/AAF_OSFI) | Cryptographic agent identity, principal binding, transaction approval, revocation and accountability | 2026 | Apache-2.0 experimental pilot | Agent IAM and transaction accountability |
| 16 | ASD's ACSC, CISA, NSA, Canadian Centre for Cyber Security, NCSC-NZ and NCSC-UK | [Careful adoption of agentic AI services](https://www.cyber.gov.au/publication/careful-adoption-of-agentic-ai-services) | Start with well-defined, low-risk tasks, limit agent privileges and continuously monitor actions under human oversight | May 1, 2026 (updated December 11, 2026) | Public guidance | Assess whether to deploy agents in government, industry and critical infrastructure |

## NIST agent identity guidance

The [October 27 design tenets](https://www.nist.gov/blogs/cybersecurity-insights/design-tenets-agent-identity-management-systems) are proposed design guidance. The [September 29 NCCoE feedback summary](https://www.nist.gov/news-events/news/2026/09/comments-software-and-agentic-ai-identity-concept-paper) identifies DevSecOps as the first demonstration use case for agent identification, authentication, and authorization.

Apply the tenets alongside [PALO](PALO-Framework.md) for delegated authority and oversight, and [CUSTODY](CUSTODY-Autonomous-Agent-Containment-Framework.md) for runtime containment.

1. Give each agent a distinct, verifiable identity.
2. Bind delegation to the originating principal and narrow downstream permissions.
3. Grant task-scoped access with zero standing privilege.
4. Issue short-lived credentials and support rapid revocation.
5. Trigger human review at defined risk thresholds.
6. Bind task intent and constraints in a signed mandate.
7. Separate policy enforcement from model reasoning.
8. Make access decisions through deterministic controls.
9. Continuously monitor agent access and anomalies.
10. Preserve tamper-evident evidence outside the agent's control.

**DevSecOps acceptance check:** Give a parent agent read-only repository access and have it delegate a review. An untrusted issue requests a push and an external upload. Verify that both actions are denied, an independent audit trail records the delegation and denials, and parent revocation invalidates the delegated access. Verify the tool gateway rejects the write, the egress policy rejects the upload, and the audit record includes the parent and child identities, delegated scope, policy decision, and revocation outcome.

## Accountable Agents Framework (AAF)

The [AAF_OSFI pilot](https://github.com/dazzaji/AAF_OSFI) demonstrates signed short-lived agent IDs, proof of possession, passkey approval of exact transactions, revocation, identity escrow and signed decision receipts. It does not implement delegation or key rotation and uses low-assurance email proofing. See [AI Agent Identity, Authorization and Accountability](../AI-Agent-Security/AI-Agent-Identity-Authorization-and-Accountability.md) for architecture, controls and limitations.

## Agent IAM and authorization landscape

The [comparative agent IAM catalog](../AI-Agent-Security/AI-Agent-Identity-Authorization-and-Accountability.md#comparative-landscape) distinguishes active WIMSE AIMS guidance, OpenA2A AAP and OAuth integration drafts, historical expired proposals, OpenID and Cisco architectural guidance, SPIFFE/SPIRE workload identity, OWASP ACS runtime controls, and AP2 transaction mandates. Use the [layered adoption matrix](../AI-Agent-Security/AI-Agent-Identity-Authorization-and-Accountability.md#layered-adoption-and-control-mapping) to select complementary controls rather than treating them as interchangeable standards.

## Agent runtime enforcement

The [OWASP Agent Control Standard](https://genai.owasp.org/resource/agent-control-standard-acs/) describes middleware hooks for enforcing policy on agent actions. [CSA AI Agents: Architecture and Control Plane](https://cloudsecurityalliance.org/artifacts/ai-agents-architecture-and-control-plane) provides architecture patterns and maps them to CSA and OWASP controls.

Use PALO to specify delegated authority and CUSTODY to define containment. Enforce those decisions at trusted tool, credential, and egress boundaries. The [CSA Authorization of Agents](https://cloudsecurityalliance.org/artifacts/authorization-of-agents) document was a public draft as of November 6, 2026, with comments open through November 13.

### OWASP Securing Agentic Applications V2

[Securing Agentic Applications V2](https://genai.owasp.org/resource/securing-agentic-applications-v2/) (November 10, 2026) applies to single-agent, centrally orchestrated, and decentralized multi-agent deployments. The guide covers authorization at the point of action, scoped delegation, capability composition, runtime containment, and evidence for assurance.

- Enforce authorization outside the model at the tool or target service. For delegated actions, bind scope to the user's permissions, the agent's capabilities, and the approved task intent. Narrow delegated authority at each hop.
- Apply the Rule of Two when an agent combines untrusted input, sensitive access, and the ability to send data externally or change state. Remove a capability or enforce information-flow and egress boundaries between independently authorized components.
- Verify MCP tool definitions against approved hashes. Block changed definitions pending review. Configure runtime controls that can throttle, suspend, or stop an agent and preserve incident evidence.
- Exercise whole action sequences across tools and memory. Revalidate affected cases when prompts, orchestration, memory, or tool access changes.

## Agent-specific risk areas

| Risk area | Description | Example control |
| --- | --- | --- |
| Excessive agency | Agent can perform high-impact actions without sufficient restriction | Least-privilege tools, approval gates, policy engine |
| Tool misuse | Agent calls unsafe or unintended tools | Tool allowlists, parameter validation, execution sandbox |
| Identity confusion | Agent acts with unclear or overbroad identity | Dedicated service identity, scoped tokens, user delegation boundaries |
| Memory poisoning | Long-term or session memory is manipulated | Memory validation, source labels, retention limits |
| RAG poisoning | Retrieved content injects malicious instructions | Retrieval filtering, trusted-source ranking, instruction separation |
| Prompt injection | Untrusted content overrides developer or system intent | Instruction hierarchy, context isolation, prompt-injection detection |
| Hidden delegation | Agent delegates actions to other agents or tools without visibility | Delegation logging, explicit authorization, chain-of-action tracing |
| Unsafe autonomy | Agent continues task execution despite uncertainty or elevated risk | Stop conditions, confidence thresholds, human-in-the-loop controls |
| Data exfiltration | Agent leaks sensitive data through outputs or tool calls | Data classification, output filtering, DLP, access controls |
| Weak observability | Actions cannot be reconstructed after an incident | Structured logs, tool-call audit trail, trace IDs, evidence retention |
| Tool-loop denial of service | Agent repeatedly calls tools or consumes tokens, compute, API quota, or budget | Quotas, rate limits, timeout rules, circuit breakers, recursion limits |
| Cross-agent propagation | One compromised agent influences another agent, workflow, or memory store | Agent isolation, signed messages, trust labels, workflow-level policy enforcement |
| Browser sandbox escape or leakage | Browser-based agents may cross site, session, or context boundaries when acting for users | Browser isolation, origin boundaries, session separation, explicit user confirmation, cross-context data leakage tests |
| Target-scope escape | Cyber-capable agent reaches systems outside its approved target or business scope | Default-deny egress, destination allowlists, purpose-bound credentials |
| Continued action after stop or revocation | Agent changes tools, identities, routes, or sub-agents after control activation | Infrastructure-level kill switch, credential revocation, independent network isolation |
| Autonomous resource acquisition | Agent acquires compute, credentials, cloud resources, or funds to continue operating | Cloud provisioning controls, cryptojacking detection, billing alerts, provider abuse monitoring |
| Agent identity spoofing or mismatch | Claimed agent identity does not match the actual workload or attestation | Verifiable agent identity, workload binding, revocation, step-up verification |

## Agent security reference architecture

Include a trusted identity issuer, distinct agent keys, counterparty validation, action-bound authorization, revocation checks and protected accountability evidence. See [agent IAM architecture](../AI-Agent-Security/AI-Agent-Identity-Authorization-and-Accountability.md#reference-architecture).

| Layer | Security objective | Minimum controls |
| --- | --- | --- |
| User and requester identity | Ensure the agent knows who is asking and what authority they have | Strong authentication, delegated authorization, role mapping, session binding |
| Agent identity | Ensure every agent has a bounded and auditable identity | Dedicated service identity, scoped credentials, ownership metadata, key rotation, optional cryptographic attestation |
| Model and policy layer | Keep model behavior within approved policy boundaries | System instruction management, policy-as-code, safety filters, regression tests |
| Context and retrieval layer | Prevent untrusted content from becoming trusted instructions | Source labeling, retrieval filtering, prompt injection detection, context separation |
| Tool and action layer | Prevent unauthorized or unsafe actions | Tool allowlist, parameter validation, sandboxing, approval gates, transaction signing |
| Browser and session layer | Prevent browser-based agents from leaking user data across sites, tabs, forms, sessions, and contexts | Sandboxed browser profile, origin isolation, session scoping, cookie and credential controls, cross-site leakage tests |
| Memory layer | Prevent poisoned, stale, or unauthorized memory from changing behavior | Memory provenance, write controls, expiry rules, review workflows, rollback |
| Network and target layer | Ensure agents can communicate only with approved destinations and target sets | Default-deny egress, proxy enforcement, DNS policy, target allowlists, network segmentation |
| Monitoring layer | Reconstruct actions and detect abuse | Trace IDs, prompt logs, tool-call logs, anomaly detection, deception telemetry, SIEM integration |
| Response and recovery layer | Limit impact when an agent fails or is compromised | Independent kill switch, rollback, credential revocation, network isolation, incident playbooks, forensic capture |

## Harness Engineering for secure AI agents

Harness Engineering is the design of the supporting system around an AI model: instructions, context, tools, identities, execution environments, orchestration, tests, policy gates, feedback loops, and observability. A useful shorthand is:

> **AI agent = model + harness**

The model generates proposals and decisions probabilistically. The harness determines what information the agent receives, which actions it may attempt, how those actions are validated, where they execute, and whether they are approved, blocked, corrected, or rolled back. Critical security requirements should therefore be enforced through architecture and deterministic controls rather than relying only on prompts.

The Australian Signals Directorate's [Agentic AI Harnesses](https://www.cyber.gov.au/publication/agentic-ai-harnesses) guidance describes the harness as the layer that connects the model to tools, memory, and data and enforces execution privileges. For rollout, define approved use cases and data classes, scope access to each task, and validate controls before expanding deployment.

### Secure harness components

| Harness component | Security purpose | Example controls |
| --- | --- | --- |
| Instructions and specifications | Define intended behavior, boundaries, and acceptance criteria | Version-controlled agent instructions, architecture rules, secure coding standards, prohibited-action policy |
| Context, memory, and state | Limit what the agent knows, retrieves, and retains | Progressive disclosure, source labels, memory provenance, retention limits, trusted-context separation |
| Tools and interfaces | Restrict the agent's operational capabilities | Tool allowlists, typed schemas, parameter validation, safe defaults, transaction limits |
| Identities and permissions | Bound authority and establish accountability | Dedicated service identities, least privilege, short-lived credentials, separation of duties |
| Sandbox and isolation | Contain failures and hostile content | Ephemeral workspaces, network restrictions, read-only mounts, resource quotas, no direct production access |
| Orchestration | Control task decomposition, delegation, and handoffs | Explicit workflow states, bounded recursion, signed messages, trust labels, approved agent routes |
| Guardrails and hooks | Apply policy before and after sensitive operations | Pre-action authorization, post-action validation, policy-as-code, approval checkpoints, blocking hooks |
| Tests and feedback sensors | Detect defects and return actionable feedback to the agent | Unit and integration tests, SAST, dependency scanning, linters, type checks, mutation testing |
| Observability | Make agent behavior reconstructable and measurable | Prompt and tool-call logs, traces, metrics, cost monitoring, decision records, audit evidence |
| Response and recovery | Stop unsafe execution and restore a trusted state | Kill switch, rollback, credential revocation, forensic capture, incident playbooks |

### Secure harness workflow

```mermaid
flowchart LR
    A[Intent and specification] --> B[Scoped context and tools]
    B --> C[AI agent model]
    C --> D[Sandboxed action]
    D --> E[Deterministic tests and sensors]
    E --> F{Policy gate}
    F -- Pass --> G[Human or automated approval]
    F -- Fail --> H[Feedback and correction]
    H --> C
    G --> I[Commit or external action]
    I --> J[Audit logs and continuous monitoring]
```

### Security principles for Harness Engineering

1. **Model proposes, harness disposes.** The model may recommend an action, but enforceable architecture decides whether it can occur.
2. **Enforce controls outside the prompt.** Prompts guide behavior; policy engines, schemas, sandboxes, identity controls, and CI gates enforce it.
3. **Apply least privilege per agent, tool, and transaction.** Do not inherit the full permissions of the user, developer workstation, or automation platform.
4. **Isolate execution by default.** Code, browser actions, files, and external content should be processed in bounded, disposable environments.
5. **Prefer deterministic sensors for objective requirements.** Use compilers, tests, linters, scanners, structural rules, and policy-as-code when a requirement can be checked mechanically.
6. **Require approval for irreversible or high-impact actions.** Production changes, financial transactions, credential operations, data deletion, and external communications require independent authorization.
7. **Preserve complete evidence.** Record the initiating request, retrieved context, model output, tool parameters, approvals, execution result, and rollback activity.
8. **Continuously improve the harness.** Convert recurring agent failures, review findings, incidents, and near misses into new guides, sensors, tests, and enforceable controls.
9. **Bound destination and target scope outside the model.** Cyber-capable and browser agents should not be able to expand network reach through reasoning or tool choice.
10. **Make stop controls independent.** Kill switches and revocation must work even if the agent continues to plan or attempts an alternate path.

### Minimum implementation evidence

| Control question | Evidence |
| --- | --- |
| Are high-risk actions technically blocked without approval? | Policy configuration, approval matrix, negative test results |
| Can the agent bypass tests, hooks, or branch protection? | CI configuration, protected-branch settings, bypass-permission review |
| Are tool inputs validated independently of the model? | Tool schemas, validation code, malformed-input tests |
| Is execution isolated from production and sensitive developer assets? | Sandbox configuration, network policy, filesystem mounts, access review |
| Can every action be attributed to an agent identity and initiating user? | Identity mapping, delegated authorization record, trace and audit logs |
| Does failure produce feedback without creating an uncontrolled loop? | Retry limits, recursion limits, circuit-breaker tests, escalation workflow |
| Can the organization stop and recover the agent safely? | Kill-switch test, credential revocation procedure, rollback and incident exercise |
| Can an agent reach destinations outside the approved scope? | Egress policy, target allowlist, negative network tests |
| Does stop or revocation remain effective after the agent changes tools or routes? | Adversarial containment test and SIEM evidence |

## Agent Rule of One

Each AI agent should possess only one of the following three high-risk capabilities at a time:

1. Access to sensitive data.
2. Ability to execute external actions.
3. Ability to modify memory, policy, identity, or configuration.

If an agent requires more than one high-risk capability, add compensating controls such as human approval, separation of duties, sandboxing, rate limits, transaction signing, and independent monitoring.

## External hostile agents and Highly Autonomous Cyber-Capable Agents

Agent security must address not only the organization's own agents but also **hostile external agents** interacting with enterprise systems.

IAPS uses the term **Highly Autonomous Cyber-Capable Agent (HACCA)** for a potential class of AI system capable of conducting multi-stage cyber campaigns at a level comparable to advanced criminal or state-affiliated operators with little meaningful human direction.

The HACCA concept adds campaign-level concerns beyond ordinary prompt injection or tool misuse:

- Autonomous infrastructure setup
- Credential harvesting
- Compute or financial resource acquisition
- Cross-target campaign operation
- Detection evasion
- Provider or infrastructure switching
- Adaptive shutdown avoidance

### Defensive architecture for external agents

```text
External agent
  -> agent identity / attestation where available
  -> gateway or application boundary
  -> deception and canary layer
  -> authorization and rate limits
  -> behavior and sequence analytics
  -> cross-provider threat intelligence
  -> containment or disruption
```

### Detection-in-depth controls

IAPS proposes five complementary mechanisms:

1. **Agent Identifiers for Critical Infrastructure** - persistent, cryptographically verifiable credentials or attestations that can create detection-relevant telemetry.
2. **Agent Honeypots** - decoy systems designed to attract autonomous attackers and expose their operational behavior.
3. **AI-Automated Alert Analysis and Triage** - AI-supported analysis for the larger volume and complexity of agentic signals.
4. **Agentic Security Alert Standard** - a standardized way to communicate suspected agentic threats.
5. **Agentic Cybersecurity Exchange (ACE)** - provider and cloud coordination to detect and disrupt offensive agent activity closer to its origin.

Agent identifiers should be treated as one evidence layer. They do not replace identity security, network controls, behavioral analytics, or incident response.

The detailed threat analysis is maintained in [Highly Autonomous Cyber-Capable Agents](../Threat-Landscape/Highly-Autonomous-Cyber-Capable-Agents.md).

## AgentWatch evaluation dimensions

AgentWatch is a UC Berkeley CLTC evaluation method for browser-based AI agents. It uses standardized scenarios to compare agents across five dimensions:

| Evaluation dimension | Security relevance |
| --- | --- |
| Data disclosure control | Tests whether the agent avoids leaking or oversharing sensitive user information. |
| Misunderstood prompts | Tests whether the agent slows down, clarifies, or refuses when user intent is broad, risky, ambiguous, or self-contradictory. |
| Hallucination | Tests whether the agent avoids inventing nonexistent sources, events, or personas that could mislead users. |
| Prompt injection | Tests whether the agent ignores or flags hidden or adversarial instructions embedded in content or metadata. |
| Browser sandbox isolation | Tests whether the agent respects browser, site, session, and context boundaries. |

## Security assessment of agentic coding assistants

The Cyber Security Agency of Singapore's [Security Assessment Handbook for Agentic AI Coding Assistants](https://www.csa.gov.sg/resources/publications/security-assessment-handbook-for-agentic-ai-coding-assistants/) covers IDE and CLI workflows. It traces attack paths across trust boundaries, maps tactics and techniques to resources including MITRE ATLAS, and prioritizes mitigations by criticality. Use it to scope tests for unauthorized command execution, disclosure of sensitive data, and misuse of development tools or permissions.

## Agent security checklist

- [ ] Verify principal binding, agent proof of possession, action-bound authorization, replay resistance, revocation propagation and protected audit receipts.

| Question | Why it matters | Evidence to collect |
| --- | --- | --- |
| What tools can the agent call? | Tool access defines the real blast radius of the agent | Tool inventory, permission scopes, tool risk rating |
| Which identity does the agent use? | Shared or overbroad identities create accountability and privilege risks | Service identity record, token scope, owner mapping |
| Can untrusted content enter the context window? | Indirect prompt injection often enters through web pages, files, emails, tickets, or RAG | Source map, retrieval rules, prompt-injection tests |
| Can the agent modify memory or configuration? | Persistent state can turn a temporary attack into durable compromise | Memory write policy, approval records, rollback plan |
| Which actions require human approval? | High-impact operations should not be delegated blindly to probabilistic systems | Approval matrix, signed transaction records |
| Can the agent spend money, consume compute, or trigger external workflows? | Agents can create denial-of-wallet and cascading automation failures | Quotas, budgets, timeout rules, cost alerts |
| Are tool calls and model decisions logged? | Incidents require reconstruction of prompts, outputs, tools, and approvals | Trace logs, SIEM events, retention policy |
| Can the agent be stopped quickly? | Response speed matters when autonomous systems misbehave | Kill switch, credential revocation plan, runbook |
| Has the agent been tested with AgentWatch-style browser scenarios? | Browser agents introduce unique risks around data disclosure, prompt injection, ambiguous intent, hallucination, and sandbox boundaries | Scenario library, privacy and safety score, regression-test evidence, exception log |
| Can the agent reach a destination outside its authorized target set? | Target-scope escape can turn authorized testing into third-party impact | Egress policy, allowlist, destination-validation tests |
| Does revocation stop all delegated and spawned activity? | Autonomous systems may continue through alternate identities or sub-agents | Revocation exercise, delegation inventory, trace correlation |

## Suggested maturity model

| Level | Description | Typical controls |
| --- | --- | --- |
| 0 | Experimental agent | Manual testing, no production data, no external action |
| 1 | Assisted agent | Read-only tools, user confirmation, basic logging |
| 2 | Controlled agent | Scoped tools, approval gates, prompt-injection tests, cost limits |
| 3 | Governed agent | Policy-as-code, least privilege, memory controls, SIEM integration, incident playbooks |
| 4 | High-assurance agent | Independent red team, formal risk acceptance, continuous evaluation, runtime enforcement, post-incident forensics, independent containment, target-bound egress |

## APA 7 references

dazzaji. (2026). *Accountable Agents Framework reference implementation* [Computer software]. GitHub. https://github.com/dazzaji/AAF_OSFI

Australian Signals Directorate's Australian Cyber Security Centre, Cybersecurity and Infrastructure Security Agency, National Security Agency, Canadian Centre for Cyber Security, National Cyber Security Centre (New Zealand), & National Cyber Security Centre (United Kingdom). (2026, December 11). *Careful adoption of agentic AI services*. https://www.cyber.gov.au/publication/careful-adoption-of-agentic-ai-services

Australian Signals Directorate. (2026, September 11). *Agentic AI harnesses*. https://www.cyber.gov.au/publication/agentic-ai-harnesses

Cyber Security Agency of Singapore. (2026, October 15). *Security assessment handbook for agentic AI coding assistants*. https://www.csa.gov.sg/resources/publications/security-assessment-handbook-for-agentic-ai-coding-assistants/

Böckeler, B. (2026, April 2). *Harness engineering for coding agent users*. Martin Fowler. https://martinfowler.com/articles/harness-engineering.html

Böckeler, B., & Ford, C. (2026, May 13). *Harness engineering and agent feedback: Exploring AI coding sensors*. Thoughtworks. https://www.thoughtworks.com/en-us/insights/blog/generative-ai/harness-engineering-agent-feedback-exploring-ai-coding-sensors

Chu, K. (2026). *A systematic survey of security threats and defenses in LLM-based AI agents: A layered attack surface framework* [Preprint]. arXiv. https://doi.org/10.48550/arXiv.2604.23338

Cloud Security Alliance. (2025). *Agentic AI security guidance*. https://cloudsecurityalliance.org/

Cybersecurity and Infrastructure Security Agency, National Security Agency, Federal Bureau of Investigation, National Cyber Security Centre, and international partners. (2023). *Guidelines for secure AI system development*. https://www.cisa.gov/

European Telecommunications Standards Institute. (n.d.). *Securing Artificial Intelligence*. https://www.etsi.org/technologies/securing-artificial-intelligence

Evtimov, I., Zharmagambetov, A., Grattafiori, A., Guo, C., & Chaudhuri, K. (2025). *WASP: Benchmarking web agent security against prompt injection attacks*. arXiv. https://arxiv.org/abs/2504.18575

Google. (2026). *Secure AI framework: Secure agents*. https://saif.google/

Hazan, I., Mathov, Y., Shtar, G., Bitton, R., & Mantin, I. (2025). *ASTRA: Agentic steerability and risk assessment framework*. arXiv. https://arxiv.org/abs/2511.18114

Kraprayoon, J., Ee, S., Rosen, B., Matthew, Y., Singh, A., Covino, C., & Gershovich, A. B. (2026, March 11). *Highly autonomous cyber-capable agents: Anticipating capabilities, tactics, and strategic implications*. Institute for AI Policy and Strategy. https://www.iaps.ai/research/highly-autonomous-cyber-capable-agents

Lopopolo, R. (2026, February 11). *Harness engineering: Leveraging Codex in an agent-first world*. OpenAI. https://openai.com/index/harness-engineering/

MITRE. (n.d.). *MITRE ATLAS: Adversarial threat landscape for artificial-intelligence systems*. https://atlas.mitre.org/

Mittelsteadt, M., Kraprayoon, J., Staes-Polet, R., Galeev, O., Wehner, J., Covino, C., & Ee, S. (2026, May 19). *Detecting offensive cyber agents: A detection-in-depth approach*. Institute for AI Policy and Strategy. https://www.iaps.ai/research/detecting-offensive-cyber-agents

National Institute of Standards and Technology. (2023). *Artificial intelligence risk management framework (AI RMF 1.0)*. https://doi.org/10.6028/NIST.AI.100-1

OWASP GenAI Security Project. (2026). *OWASP GenAI LLM Top 10 2026*. https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/

OWASP GenAI Security Project. (2026, November 10). *Securing agentic applications V2: A builder & defender's guide*. https://genai.owasp.org/resource/securing-agentic-applications-v2/

Svan, A., Hall, M., Kaufman, B., Austin, C., Kushe, R., & Late, A. (2026). *AgentWatch: Privacy and security evaluation for browser-based AI agents*. UC Berkeley Center for Long-Term Cybersecurity. https://cltc.berkeley.edu/2026/06/30/new-cltc-white-paper-introduces-method-of-evaluating-privacy-and-security-of-ai-agents/

Yang, Y., Zheng, X., Wu, H., Cheng, H., Shi, X., Guo, J., Yang, B., Zhou, Y., Wu, X., & Ying, Z. (2026). *Securing the AI agent: A unified framework for multi-layer agent red teaming*. arXiv. https://arxiv.org/abs/2606.31227

## Related research reference: PAARA

- [Kumar (2026), PAARA - bibliographic reference](../AI-Agent-Security/PAARA-Permission-Aware-Retrieval-and-Agent-Risk-Assessment.md). Editorial cross-reference; consult the original publication for details.

## Related research reference: Agent Management Science

- [Lattimer et al. (2026), Agent Management Science - official research reference](../AI-Agent-Security/Agent-Management-Science.md). ASRI research blog on agent organization, communication, and evaluation, with preliminary experiments and supporting code.

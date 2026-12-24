# AI Governance and Assurance Frameworks

[AI Control, Containment and Recursive Self-Improvement: multilingual literature (2026)](../AI-Control-Containment/README.md) - 13 annotated international sources and a comparison of governance, enforceability and monitor assessment.

## Recursive self-improvement governance (SaferAI, December 2026)

[When AI Checks AI: A Governance Structure for Recursive Self-Improvement](SaferAI-When-AI-Checks-AI-RSI-Governance.md) proposes a 17-element oversight structure with 13 requirements covering action gateways, independent cross-provider monitoring, risk-tiered authorization, tamper-evident records and external oversight. Its five incident walkthroughs are hypothetical; this is a research proposal, not a deployed or validated standard.

This page maps AI governance, assurance, safety, cybersecurity, responsibility, and quantitative risk frameworks that can help organizations design, deploy, evaluate, monitor, and audit AI systems.

## Framework comparison

| # | Organization | Framework / standard / resource | Goal / function | Release date | Open source / public | Primary use |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | NIST | AI Risk Management Framework 1.0 | Voluntary framework to manage AI risks to individuals, organizations, and society | 2023 | Yes | Enterprise AI risk management |
| 2 | NIST | AI RMF Generative AI Profile, NIST AI 600-1 | Profile for identifying and managing unique risks from generative AI | 2024 | Yes | GenAI governance and assurance |
| 3 | NIST | AI RMF Critical Infrastructure Profile concept | Forthcoming profile for trustworthy AI in critical infrastructure | 2026 concept note | Yes | Critical infrastructure AI governance |
| 4 | ISO / IEC | ISO/IEC 42001 | AI management system standard | 2023 | Public standard, paid text | AI governance management system |
| 5 | ISO / IEC | ISO/IEC 23894 | Guidance on AI risk management | 2023 | Public standard, paid text | AI risk lifecycle management |
| 6 | ISO / IEC | ISO/IEC 23053 | Framework for AI systems using machine learning | 2022 | Public standard, paid text | AI system lifecycle and architecture |
| 7 | OECD | OECD AI Principles | Human-centered values, transparency, robustness, accountability, and inclusive growth | 2019, updated | Yes | Policy and responsible AI alignment |
| 8 | European Union | EU AI Act | Risk-based legal framework for AI systems and GPAI models | 2024 | Yes | Legal compliance and market access |
| 9 | European Commission | General-Purpose AI Code of Practice | Voluntary compliance tool for GPAI transparency, copyright, safety, and security obligations | 2025 | Yes | GPAI provider assurance |
| 10 | ENISA | AI cybersecurity guidance | Cybersecurity threats, controls, and lifecycle considerations for AI | 2020 onwards | Yes | EU AI cybersecurity governance |
| 11 | ETSI | Securing Artificial Intelligence standards family | AI cybersecurity, privacy, transparency, platform security, vulnerability disclosure, and baseline security | 2019 onwards | Yes | AI security assurance and standardization |
| 12 | Cloud Security Alliance | AI Controls Matrix | Control mapping for AI risks and governance evidence | 2024 | Yes | Control assurance and audit mapping |
| 13 | Google | Secure AI Framework | Practitioner guide for secure AI design, deployment, operations, and agents | 2023 onwards | Yes | Security engineering governance |
| 14 | Microsoft | Responsible AI Standard and AI security guidance | Internal governance model and operational guidance for responsible AI and security | 2022 onwards | Public guidance | Enterprise responsible AI implementation |
| 15 | CISA, NSA, FBI, UK NCSC, and partners | Guidelines for Secure AI System Development | Secure AI design, development, deployment, and operation | 2023 | Yes | Secure lifecycle governance |
| 16 | OpenAI | Preparedness Framework | Frontier model risk tracking and safeguards for cyber, CBRN, persuasion, and autonomy risks | 2023, updated | Public document | Frontier AI safety governance |
| 17 | Anthropic | Responsible Scaling Policy | Capability-linked safety and security requirements for advanced AI systems | 2023, updated | Public document | Frontier AI risk governance |
| 18 | Google DeepMind | Frontier Safety Framework | Severe-risk identification and mitigation for frontier AI models | 2024, updated | Public document | Frontier safety assurance |
| 19 | UK AI Security Institute | AI safety evaluations | Independent evaluation of advanced AI systems | 2023 onwards | Public | Frontier model evaluation |
| 20 | MLCommons | AILuminate | AI safety benchmark and risk/reliability evaluation | 2024 onwards | Yes | Model behavior assurance |
| 21 | FAIR Institute | [FAIR-AIR Approach](FAIR-AIR-Approach.md) | Five-stage FAIR-based approach for contextualizing, scoping, quantifying, prioritizing, treating, and communicating GenAI cyber risk in financial terms | February 2024 | Yes | Quantitative AI cyber risk analysis and investment prioritization |
| 22 | Collins Mwange / AIAF Community | [AI Assurance Framework - AIAF Sentry](https://github.com/mbwika/AI-Assurance-Framework) | Open-source, evidence-driven platform for continuous assurance across models, RAG, agents, runtime, deployment, supply chain, and compliance | 2026 | Yes - Apache License 2.0 | Operational AI assurance, adoption triage, control validation, continuous monitoring, and evidence export |
| 23 | AIUC-1 Consortium | [AIUC-1](https://www.aiuc-1.com/) | Industry-developed security, safety, reliability, accountability, data and privacy assurance standard with certification requirements for enterprise AI agents | 2026, refreshed quarterly | Public requirements; certification and third-party audit model | AI-agent vendor assurance, procurement due diligence, control testing, and certification |
| 24 | Jan van Dijke | [AI Baseline Control Framework (AI BCF)](https://aibcf.org/) | Practical baseline of 20 AI governance controls mapped to NIST AI RMF, ISO/IEC 42001, and the EU AI Act | October 2, 2026 - v1.0 | Free, public framework - CC BY-SA 4.0 | AI governance baseline, system inventory, AI access control, and operational monitoring |
| 25 | Institute for Technology Stewardship | [CI-AIGAF v1.0](https://www.technologystewardship.org/ci-aigaf.html) | Evidence-bound AI operational authority, lifecycle assurance and safe recovery for essential services | August 24, 2026 | Public specification; independent framework | Critical infrastructure AI governance and operational assurance |

## CI-AIGAF - Critical Infrastructure AI Governance and Assurance Framework

[CI-AIGAF v1.0](https://www.technologystewardship.org/ci-aigaf.html) is an independent framework published by the Institute for Technology Stewardship on August 24, 2026 (framework author: Gaurav Arora). It addresses AI-enabled services affecting critical infrastructure and essential services. Its distinctive principle is that technical capability and successful evaluation do not themselves authorize operational action.

| Component | Operational purpose |
| --- | --- |
| P01-P18 across six concurrent domains | Govern authorization, resilience and human command; identity and suppliers; response and continuity; output and information integrity; public-interest and systemic risk |
| R0 and G0-G9 | Lifecycle review and authorization gates |
| EQ1-EQ9 | Assess evidence quality and consider contradictory evidence |
| Assurance Validity Envelope (AVE) | Set the conditions under which assurance findings remain valid |
| Operational Authority Envelope (OAE) | Bound the permitted scope of AI-enabled actions |
| P13 | Integrate assurance findings and formally authorize, restrict, suspend or restore authority |

### Recommended use within AI Cyber Shield

- For AI-enabled critical infrastructure and OT, define permitted actions and prohibited actions before operational deployment; bind permissions to identities, tools, assets and operating conditions.
- Test independent safeguards against credible time-to-harm, demonstrable intervention latency, and safe recovery; do not rely on nominal human oversight alone.
- Maintain a traceable assurance case covering evidence quality, counterevidence, unresolved risk, configuration changes, runtime restrictions, fallback and reauthorization.
- Test cross-sector dependencies, common-mode failures and cascading service disruptions; include suppliers and shared AI services.
- Combine this framework with applicable sector regulation, functional safety, NIST AI RMF, ISO/IEC 42001 and existing technical security controls. CI-AIGAF is not an official standard, regulatory instrument or certification scheme. Its operational effectiveness must be validated in each deployment.

## AI Baseline Control Framework (AI BCF)

[AI BCF](https://aibcf.org/) is a practitioner-developed framework by Jan van Dijke. Version 1.0 provides 20 AI governance controls across five categories: Govern, Comply, Register, Access, and Track. The framework publishes mappings to NIST AI RMF, ISO/IEC 42001, and the EU AI Act.

| Category | Focus |
| --- | --- |
| Govern | Policies, ownership, roles, training, and risk management |
| Comply | Applicable legal obligations, transparency, and higher-risk use requirements |
| Register | Inventory of deployed AI systems, their purposes, and proportionality |
| Access | Access rights and credentials for AI systems, including autonomous systems |
| Track | Effectiveness, feedback, errors, and operational metrics |

Controls distinguish **Baseline** requirements applicable to organizations using AI, optional **Tier II** depth, and **Trigger** controls that apply when a stated condition is met.

### Recommended use within the AI Cyber Shield

- Use the [control catalog](https://aibcf.org/controls/) as a starting checklist for AI governance ownership, inventory, access discipline, and monitoring.
- Assign control owners and collect organization-specific evidence alongside the repository's governance domains and assurance evidence package.
- Complement the baseline with threat modeling, agent containment, technical security testing, and incident response controls.
- Treat the published mappings as framework-provided crosswalks. Adoption alone does not establish certification or legal compliance.

## AIUC-1

[AIUC-1](https://www.aiuc-1.com/) is an industry-developed assurance standard and certification scheme focused on enterprise AI agents. It organizes requirements across data and privacy, security, safety, reliability, accountability, and societal misuse. Its controls address issues such as adversarial robustness, unauthorized agent actions, access control, deployment security, unsafe tool calls, hallucinations, activity logging, incident planning, vendor due diligence, and independent testing.

### Recommended use within the AI Cyber Shield

- Use AIUC-1 as a practical vendor-assurance and procurement checklist for AI-agent products and services.
- Map its agent-specific requirements to NIST AI RMF, ISO/IEC 42001, CSA AI Controls Matrix, MITRE ATLAS, OWASP guidance, and the repository's agent-security controls.
- Require technical evidence for high-risk claims, including adversarial testing, authorization enforcement, tool-call restrictions, logging, incident response, and data-isolation testing.
- Treat certification as one input to risk acceptance rather than as proof that an agent is secure, safe, legally compliant, or suitable for every deployment context.
- Reassess certified systems after material changes to models, tools, permissions, data sources, deployment architecture, or autonomy.

## AI Assurance Framework - AIAF Sentry

[AIAF Sentry](https://github.com/mbwika/AI-Assurance-Framework) is an open-source operational assurance platform developed by Collins Mwange and the AIAF community. It should be treated as an implementation and evidence-generation layer rather than as a formal standard or independent certification scheme. It can complement NIST AI RMF, ISO/IEC 42001, OWASP, MITRE ATLAS, the EU AI Act, and secure development guidance by translating governance and security expectations into technical assessments, evidence records, runtime controls, and recurring assurance activities.

### Key capabilities

1. External-model intake, adoption triage, live behavioral probing, and uncertainty-aware risk assessment.
2. AI red-team execution through garak and PyRIT, including prompt-injection, jailbreak, extraction, and misuse testing.
3. Non-executing artifact serialization scanning for pickle, safetensors, and ONNX model artifacts.
4. Model-card enrichment, model-signing verification, AI supply-chain provenance, CycloneDX ML-BOM import and export, and vulnerability-advisory matching.
5. RAG security-posture assessment covering access control, tenant isolation, index freshness, embedding provenance, and untrusted-content handling.
6. Agentic AI security validation, runtime tool authorization, per-tool invocation risk scoring, and agent containment actions such as suspension, quarantine, and tool blocking.
7. Continuous assurance scheduling, anomaly and vulnerability scans, incident creation, historical metrics, governance reporting, and evidence packaging.
8. Interoperability and evidence exports for SIEM, OSCAL, SARIF, compliance mappings, and assurance-report snapshots.

### Recommended use within the AI Cyber Shield

- Use AIAF Sentry as a reference implementation for converting governance requirements into testable controls and auditable evidence.
- Evaluate it as a laboratory platform for model intake, RAG assurance, agent authorization, supply-chain checks, red teaming, and continuous monitoring.
- Map its generated evidence to the repository's governance domains, assurance package, AI red-team guidance, agent-security controls, and system-hardening requirements.
- Validate the platform's security architecture, configuration, deployment model, authentication, secret management, and integration boundaries before organizational adoption.
- Do not treat successful execution of the platform as proof of regulatory compliance, certification, or complete system safety. Independent review and organization-specific risk acceptance remain necessary.

## Apollo Research: Embedded Evaluations for Scheming

Apollo Research's [September 30 principles](https://www.apolloresearch.ai/blog/principles-for-embedded-evaluations) and [October 1, 2026 proposal](https://www.apolloresearch.ai/blog/towards-embedded-evaluations-for-scheming-propensities) describe claim-based independent assessment, not a certification standard.

The proposal asks whether training incentivizes concealed pursuit of unintended goals, whether evaluations reveal a propensity toward it, whether internal deployment contains such attempts, and whether relevant reasoning would be detectable. These are claims to investigate, not established properties of assessed systems. Missing detections are informative only with adequate coverage and detection capability.

### Repository assessment record

The following evidence template is an AI Cyber Shield recommendation.

| Record | Required detail |
| --- | --- |
| Claim and scope | System version, activity, period, exclusions, and a falsifiable claim |
| Evaluator access | Requested, granted, denied, or withdrawn access and resulting uncertainty |
| Evidence | Configuration records, relevant trajectories, monitoring coverage, held-out exercises, and independent outcomes |
| Review | Disposition of flagged cases, escalation, response, and unresolved contradictions |
| Independence | Funding and publication constraints, redactions, and limitations on conclusions |
| Reassessment | Trigger after a material change to training, architecture, tools, or deployment |

Document an inconclusive result when evidence cannot support a claim. Retain traceability from conclusions to records. Treat reasoning traces as supplemental evidence and verify actions independently.

See [CETaS Behavioural Assurance](CETaS-Behavioural-Assurance-of-Agentic-AI.md), [Persuasion Undermining Control](FAR-AI-Persuasion-Undermining-Control.md), and [Agent Monitoring and Control Evaluation](../AI-Agent-Security/Agent-Monitoring-and-Control-Evaluation.md).

## Governance domains

| Domain | Description | Example evidence |
| --- | --- | --- |
| Accountability | Clear ownership for AI system risk, approval, deployment, monitoring, and retirement | RACI, named risk owner, executive approval record |
| Risk classification | Classification of system purpose, impact, autonomy, data sensitivity, and legal category | AI system risk register, EU AI Act classification, impact assessment |
| Quantitative risk analysis | Scenario-based estimation of probable AI loss event frequency, magnitude, key risk drivers, and residual exposure | FAIR-AIR analysis, loss exposure distribution, assumptions register, treatment comparison |
| Secure AI lifecycle | Security gates across design, data, training, fine-tuning, deployment, inference, and retirement | SDLC policy, secure design review, release gates |
| Data governance | Provenance, consent, minimization, privacy, quality, and dataset integrity | Dataset cards, data lineage, DPIA, poisoning tests |
| Model governance | Model selection, evaluation, versioning, rollback, monitoring, and retirement | Model card, evaluation report, version registry, rollback plan |
| Agent governance | Tool permissions, autonomy levels, human approval, memory, identity, and action control | Tool registry, approval matrix, agent risk rating |
| Safety and misuse | Assessment of harmful capability, abuse cases, dual-use risks, and safeguards | Red team report, misuse case analysis, safety evaluation |
| Cybersecurity | Controls against prompt injection, model theft, data leakage, poisoning, supply-chain compromise, and tool misuse | Threat model, penetration test, AI red team evidence |
| Transparency | User disclosure, explainability, traceability, and documentation | Transparency notice, model card, system card, audit log |
| Incident response | Playbooks for AI incidents, vulnerability disclosure, rollback, evidence, and communication | AI incident playbook, PSIRT process, forensic package |
| Continuous assurance | Ongoing monitoring, drift detection, re-evaluation, and independent review | Monitoring dashboard, periodic review, audit report |

## Agent IAM assurance mapping

Use the [agent IAM comparison and control mapping](../AI-Agent-Security/AI-Agent-Identity-Authorization-and-Accountability.md#layered-adoption-and-control-mapping) to distinguish workload attestation, delegated authority, runtime enforcement, signed payment mandates and accountability evidence. Draft or vendor guidance is not a certification basis.

## Assurance evidence package

For agent accountability, collect evidence of principal binding, explicit authorization, human transaction approval, revocation enforcement, signed decision receipts and controlled identity disclosure. The experimental [AAF reference implementation](../AI-Agent-Security/AI-Agent-Identity-Authorization-and-Accountability.md) illustrates these mechanisms, but does not establish legal accountability or certification.

| Evidence artifact | Purpose |
| --- | --- |
| AI system card | Summarizes system purpose, users, data, models, tools, risks, limitations, and controls |
| AI risk register | Tracks risks, owners, severity, mitigations, residual risk, and review dates |
| Quantitative AI risk analysis | Documents the scoped loss event scenario, probability ranges, loss magnitude, key risk drivers, assumptions, uncertainty, and treatment economics |
| Threat model | Maps threats across identity, prompt, context, model, data, tools, agents, infrastructure, and supply chain |
| Evaluation report | Records safety, security, robustness, fairness, privacy, and performance test results |
| Red team report | Documents adversarial testing, exploit paths, severity, and remediation |
| Data provenance record | Shows origin, license, sensitivity, quality, and integrity of datasets and RAG sources |
| Model registry record | Tracks model version, hashes, lineage, evaluation, deployment state, and rollback options |
| Control mapping | Maps controls to NIST AI RMF, ISO/IEC 42001, CSA AI Controls Matrix, ETSI, OWASP, and EU AI Act obligations |
| Incident playbook | Defines escalation, containment, communication, legal review, and lessons learned |
| Human oversight matrix | Defines when human approval, human review, or human override is required |

## Suggested governance workflow

1. Inventory AI systems, models, agents, datasets, tools, APIs, and third-party dependencies.
2. Classify each system by risk, autonomy, data sensitivity, sector, and legal/regulatory category.
3. Create a system-specific threat model using AI STRIDE, MITRE ATLAS, OWASP LLM Top 10, and agent-specific risks.
4. Translate material threats and control failures into precise loss event scenarios and use FAIR-AIR when financial quantification would improve the decision.
5. Map controls to NIST AI RMF, ISO/IEC 42001, CSA AI Controls Matrix, ETSI, EU AI Act, AIUC-1, and secure AI lifecycle guidance.
6. Define assurance evidence before deployment, including evaluation, red teaming, model documentation, quantitative risk evidence, and incident response evidence.
7. Establish continuous monitoring for drift, abuse, prompt injection, unsafe tool use, data leakage, cost anomalies, and policy violations.
8. Reassess after model updates, new tools, new data sources, new jurisdictions, high-impact incidents, or material changes in autonomy.

## Relationship between governance and security

AI governance is not only policy. It must produce enforceable technical and operational controls. For high-impact AI systems, governance should connect directly to secure architecture, runtime policy enforcement, logging, incident response, red teaming, vulnerability disclosure, and quantified decision support.

| Governance requirement | Security implementation |
| --- | --- |
| Accountability | Named system owner, security owner, model owner, data owner, and tool owner |
| Risk-informed investment | FAIR-AIR scenario analysis, key risk drivers, control-effect estimates, treatment cost, and residual exposure |
| Human oversight | Approval gates, override mechanisms, escalation rules, evidence capture |
| Transparency | User notices, traceable outputs, model and system documentation |
| Robustness | Evaluation suites, adversarial testing, drift monitoring, rollback |
| Cybersecurity | Threat modeling, least privilege, sandboxing, secure SDLC, monitoring |
| Privacy | Data minimization, access control, privacy testing, retention limits |
| Incident handling | AI incident playbooks, coordinated vulnerability disclosure, post-incident review |

## References

dazzaji. (2026). *Accountable Agents Framework reference implementation* [Computer software]. GitHub. https://github.com/dazzaji/AAF_OSFI

Apollo Research. (2026, September 30). *Principles for embedded evaluations*. https://www.apolloresearch.ai/blog/principles-for-embedded-evaluations

Apollo Research. (2026, October 1). *Towards embedded evaluations for scheming propensities*. https://www.apolloresearch.ai/blog/towards-embedded-evaluations-for-scheming-propensities

AIUC-1 Consortium. (2026). *AIUC-1: The standard for AI agent security, safety and reliability*. https://www.aiuc-1.com/

Anthropic. (2026). *Responsible scaling policy*. https://www.anthropic.com/responsible-scaling-policy

Cloud Security Alliance. (2024). *AI controls matrix*. https://cloudsecurityalliance.org/

Cybersecurity and Infrastructure Security Agency, National Security Agency, Federal Bureau of Investigation, National Cyber Security Centre, and international partners. (2023). *Guidelines for secure AI system development*. https://www.cisa.gov/

European Commission. (2025). *General-purpose AI code of practice*. https://digital-strategy.ec.europa.eu/

European Telecommunications Standards Institute. (n.d.). *Securing Artificial Intelligence*. https://www.etsi.org/technologies/securing-artificial-intelligence

European Union. (2024). *Artificial Intelligence Act*. https://artificialintelligenceact.eu/

FAIR Institute. (2024). *FAIR-AIR approach playbook: Using a FAIR-based risk approach to expedite AI adoption at your organization*. https://www.fairinstitute.org/hubfs/FAIR-AIR%20Approach%20Playbook.pdf

Google. (2023). *Secure AI framework*. https://saif.google/

Google DeepMind. (2024). *Frontier safety framework*. https://deepmind.google/

Institute for Technology Stewardship. (2026, August 24). *CI-AIGAF v1.0: Critical infrastructure AI governance & assurance framework: Public framework specification* (Version 1.0). https://www.technologystewardship.org/ci-aigaf.html

International Organization for Standardization. (2022). *ISO/IEC 23053:2022 Framework for artificial intelligence systems using machine learning*. https://www.iso.org/

International Organization for Standardization. (2023). *ISO/IEC 23894:2023 Artificial intelligence: Guidance on risk management*. https://www.iso.org/

International Organization for Standardization. (2023). *ISO/IEC 42001:2023 Artificial intelligence: Management system*. https://www.iso.org/

Microsoft. (2022). *Responsible AI standard*. https://www.microsoft.com/ai/responsible-ai

Mwange, C. (2026). *AI Assurance Framework (AIAF Sentry)* [Computer software]. GitHub. https://github.com/mbwika/AI-Assurance-Framework

National Institute of Standards and Technology. (2023). *Artificial intelligence risk management framework (AI RMF 1.0)*. https://doi.org/10.6028/NIST.AI.100-1

National Institute of Standards and Technology. (2024). *Artificial intelligence risk management framework: Generative artificial intelligence profile*. https://doi.org/10.6028/NIST.AI.600-1

OpenAI. (2024). *Preparedness framework*. https://openai.com/safety/preparedness/

Organisation for Economic Co-operation and Development. (2019). *OECD principles on artificial intelligence*. https://oecd.ai/

UK AI Security Institute. (2024). *AI safety evaluations*. https://www.aisi.gov.uk/

van Dijke, J. (2026, October 2). *AI Baseline Control Framework (AI BCF)* (Version 1.0). https://aibcf.org/

## Related research reference: PAARA

- [Kumar (2026), PAARA - bibliographic reference](../AI-Agent-Security/PAARA-Permission-Aware-Retrieval-and-Agent-Risk-Assessment.md). Editorial cross-reference; consult the original publication for details.

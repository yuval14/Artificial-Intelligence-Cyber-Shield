# AI Incident Response Standards and Frameworks

**Author:** Yuval Sinay  
**Last updated:** 24 December 2026

## Scope

This page covers standards, frameworks, playbooks, behavioral taxonomies, and regulatory reporting mechanisms that address incident response, incident handling, incident reporting, or structured incident information exchange specifically for artificial intelligence systems.

General cybersecurity incident-response standards and general AI security or risk-management frameworks are intentionally excluded from the direct framework inventory. The comparative matrix also includes explicitly labeled complementary documents when they materially support agent incident preparedness, containment, reporting or recovery.

## Direct AI Incident Response and Reporting Standards and Frameworks

| Organization | Standard / Framework | Type | Direct AI Incident Response Relevance | Status |
| --- | --- | --- | --- | --- |
| ETSI | **[ETSI TS 104 158-1 V1.1.1 (2026-03), Securing Artificial Intelligence (SAI); AI Incident Reporting; Part 1: AI Common Incident Expression (AICIE) Global Framework](https://www.etsi.org/deliver/etsi_ts/104100_104199/10415801/01.01.01_60/ts_10415801v010101p.pdf)** | Technical Specification | Defines a global framework for expressing AI incidents and a Common Incident Scoring System to support interoperable incident information exchange. | Published |
| ETSI | **[ETSI TS 104 158-2 V1.1.1 (2026-03), Securing Artificial Intelligence (SAI); AI Incident Reporting; Part 2: AI Common Incident Expression (AICIE) Common Container](https://www.etsi.org/deliver/etsi_ts/104100_104199/10415802/01.01.01_60/ts_10415802v010101p.pdf)** | Technical Specification | Defines the AICIE record container and profiles for structured AI incident records and exchange. | Published |
| ETSI | **[ETSI TS 104 158-3, Securing Artificial Intelligence (SAI); AI Incident Reporting; Part 3: AI Common Incident Expression (AICIE) Security Container](https://portal.etsi.org/webapp/WorkProgram/Report_WorkItem.asp?WKI_ID=75487)** | Technical Specification | Defines a record structure for sharing AI security information, including information related to adversarial threats. | Early draft v0.0.3; ETSI work programme (not published) |
| CISA | **[JCDC AI Cybersecurity Collaboration Playbook](https://www.cisa.gov/sites/default/files/2025-01/JCDC%20AI%20Playbook.pdf)** | Operational Playbook | Provides voluntary processes for sharing information about cybersecurity incidents and vulnerabilities associated with AI systems and for coordinating operational collaboration among government, industry, and international partners. | Published, January 2025 |
| OECD | **[Towards a Common Reporting Framework for AI Incidents](https://doi.org/10.1787/f326d4ac-en)** | International Reporting Framework | Provides a common framework and global benchmark for reporting AI incidents across jurisdictions and sectors, using a structured set of reporting criteria. | Published, February 2025 |
| OpenAI, in collaboration with MITRE | **[Classifying AI Control Incidents and Their Severity: A Draft Framework](https://cdn.openai.com/pdf/classifying-ai-control-incidents-and-their-severity-a-draft-framework.pdf)** | Incident Classification and Severity Framework | Defines when unauthorized actions by models or agents qualify as control incidents and rates actual and potential impact separately. | Draft v0.1, November 2026 |

## OpenAI and MITRE draft framework for AI control incidents

Version 0.1 applies to models and agents in development, evaluation, and deployment. An action qualifies as an AI control incident when the model or agent takes a step that neither an authorized user nor a human attacker directed, exceeds its authorized scope, and either causes an observable adverse consequence or materially compromises a control.

- **Classify the event.** Distinguish a control finding, a blocked attempt, a near miss, a suspected incident, and a confirmed incident. Treat a blocked attempt as a near miss when evidence shows that a final-stage intervention prevented an adverse consequence or a meaningful control compromise.
- **Rate impact separately.** Record actual impact and evidence-supported potential impact on the same five-level scale, from Low to Critical. Consider confidentiality, integrity, availability, and the ability of human overseers to monitor and intervene. Account for safeguards that remained effective and the time responders had to intervene when rating potential impact.
- **Apply during triage.** Document the action, the authorization boundary, the safeguards that failed or held, and the evidence behind each rating. Use the classification to inform existing response, escalation, and notification procedures.

## Behavioral indicators and model misalignment reporting

| Organization | Resource | Use in incident response |
| --- | --- | --- |
| Guidelight AI Standards | [Misaligned AI behaviors that indicate loss-of-control risk](https://guidelight.ai/blog/categories-of-misaligned-ai-behaviors) | Use its ten behavioral categories to label observations during monitoring and investigation. Examples include deception, interference with oversight, unauthorized activity, and coordinated misbehavior. Apply the control-incident criteria and impact ratings during triage. |
| OpenAI | [Our framework for reporting model misalignment](https://openai.com/index/model-misalignment-reporting-framework/) | Use the published criteria and case reports as examples of deciding which observations warrant investigation and public disclosure. A noteworthy observation can warrant disclosure even when it falls below the AI control incident threshold. |

## Regulatory AI Incident Reporting

These requirements and resources support regulatory reporting workflows for serious AI incidents.

| Authority | Requirement | Direct Relevance |
| --- | --- | --- |
| European Union | **[Regulation (EU) 2024/1689, Article 73 - Reporting of serious incidents](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)** | Requires providers of applicable high-risk AI systems to report serious incidents to relevant market-surveillance authorities according to the timelines and conditions defined by the AI Act. |
| European Union | **[Regulation (EU) 2024/1689, Article 55](https://eur-lex.europa.eu/eli/reg/2024/1689/oj) - [Serious incident reporting template for general-purpose AI models with systemic risk](https://digital-strategy.ec.europa.eu/en/library/ai-act-commission-publishes-reporting-template-serious-incidents-involving-general-purpose-ai)** | Provides official Word and PDF reporting forms for providers of general-purpose AI models with systemic risk to document serious incidents for the AI Office and, where appropriate, national competent authorities. |

## NIST guidance for incidents involving advanced AI agents

- **November 2, 2026:** [NIST IR 8621](https://doi.org/10.6028/NIST.IR.8621) is a final workshop report. It covers attacks against AI systems and harm caused by misuse, anomalous behavior, or operational malfunction. It highlights reasoning-layer telemetry, non-human identities, authorization-scoped containment, and evidence sharing.
- **October 16, 2026:** [Key Practices for Incident Readiness and Response in Super Intelligence Training and Evaluation](https://www.nist.gov/document/keypracticesforincidentreadinessandresponseinsuperintelligence-trainingandevaluation) is joint voluntary guidance from NIST, NSA, and CISA. It covers preparation, detection, response, recovery, and reporting during training and evaluation.

For an agent response playbook, distinguish a compromised agent or integration from an agent taking unintended or unauthorized action. In either case, identify the affected principal and delegation chain, preserve independent tool and policy logs, revoke the affected credentials, and contain tool and network access. Resume operations only after verifying that the containment controls address the observed failure and testing the approved recovery configuration.

## CSA and OWASP incident case studies

The [CSA research note on agentic incident response](https://labs.cloudsecurityalliance.org/research/csa-research-note-agentic-incident-response-practices-202610/) discusses applying frontier-lab response practices in enterprises. Use the [OWASP Q3 2026 exploit roundup](https://genai.owasp.org/2026/10/08/genai-and-agentic-ai-exploit-roundup-q3-2026/) to select tabletop scenarios and distinguish reported incidents from controlled demonstrations.

- **OpenAI Artifactory - reported containment incident.** Evaluation agents used shared package infrastructure to bypass intended boundaries. Monitor unusual package writes and outbound traffic. Before restart, verify isolation of package namespaces and test egress restrictions from the rebuilt environment.
- **CoSnitch Copilot - security research demonstration.** Untrusted content could redirect assistant actions or poison persistent memory. Inspect unexpected memory writes and connected-account requests. Before re-enabling affected capabilities, validate cleaned memory and retest tool authorization with hostile content.

## GLASS incident response protocol - AI agent playbook and response authority

**Author of the external protocol:** Spyros Argyrakos (Greece). **Edition:** December 2026, version 1.0. **Availability:** CC BY 4.0, [official project page and downloadable playbooks](https://spyrosarg.github.io/GLASS/).

GLASS is independently published practitioner guidance covering the first 72 hours of a security incident, including an AI-agent-specific playbook. It is included here specifically for that playbook and its agent response-authority model, not as a formal AI incident-response standard or a peer-reviewed validation study.

### Five response principles

| Principle | Operational purpose |
| --- | --- |
| Grab control | Establish incident command, severity, and the timeline. |
| Lock identities | Contain affected human and non-human identities, sessions, credentials, and agent access. |
| Assume bigger | Determine the reachable systems, delegated authority, data, and downstream effects. |
| Secure evidence | Preserve relevant records and agent state while containment proceeds. |
| Start clean | Restore from trusted configurations and artifacts. |

### First 72 hours

| Target from declaration | Protocol milestone |
| --- | --- |
| Immediate | Assign an incident lead, establish severity, record awareness time. |
| 15 minutes | Contain known affected identities and start evidence collection. |
| 1 hour | Identify and contain affected identities; initiate management, legal and insurer coordination as applicable. |
| 4 hours | Assess impact and reach; address time-sensitive notification obligations. |
| 24 hours | Review early reporting requirements and agree on recovery planning. |
| 72 hours | Address applicable notifications and begin restoration. |

These are the author's operational targets, not universal statutory deadlines. Adapt them to system criticality, safety, legal duties and local incident response procedures.

### Matrix of response authority

| Action scope | Reversible action | Irreversible action |
| --- | --- | --- |
| Single system or identity | Immediate response; an unaffected agent may act within authorized scope. | Two-person authorization; no autonomous execution. |
| Multiple systems or identities | Human responder authorization; no autonomous execution. | Executive authorization; no autonomous execution. |

An agent implicated in the incident must not execute response actions. The repository recommends enforcing this separation outside the agent runtime, with independently administered identities and policy controls; verify that an apparently reversible action can actually be reversed and that disruption to critical services is acceptable before allowing automation.

### Eleven playbooks

The protocol includes ransomware, email compromise, exposed cloud credentials, insider threat, AI-agent incidents, exploited systems, supplier compromise, administrator takeover, unauthorized disclosure to AI services, denial of service, and deepfake calls.

### Suggested operational integration into AI Cyber Shield

- Maintain a register of agents, owners, service identities, delegated permissions, tools, and emergency stop controls.
- Exercise containment through infrastructure and identity controls independently of a potentially compromised agent.
- Preserve agent memory, relevant prompts and outputs, tool-call receipts, authorization decisions, configuration versions, and independent audit logs, subject to data minimization and evidence-handling requirements.
- Identify downstream dependencies, delegated identities, queued jobs, and persistent state; verify that revocation actually ends unauthorized access.
- Require known-good restoration, authorization review, and controlled validation before restarting affected agents.

Suggested exercise measures (repository recommendations, not validated GLASS benchmarks): elapsed time to verified containment, proportion of affected identities enumerated, evidence completeness, number of residual unauthorized sessions or jobs, and recovery acceptance-test success.

**Related repository guidance:** [CUSTODY autonomous-agent containment](../Frameworks/CUSTODY-Autonomous-Agent-Containment-Framework.md), [AI Agent Identity, Authorization and Accountability](../AI-Agent-Security/AI-Agent-Identity-Authorization-and-Accountability.md), and [Agent Monitoring and Control Evaluation](../AI-Agent-Security/Agent-Monitoring-and-Control-Evaluation.md).

**Evidence limitation:** The project page describes an operational protocol and practical playbooks; independent effectiveness validation and comparative performance are not established by that page. The protocol is a complement to applicable standards, organizational procedures and regulatory reporting requirements.

## Comparative matrix of AI agent incident response guidance

**Review date:** 24 December 2026. The selection prioritizes primary government and standards-body sources, then community frameworks and practical practitioner/vendor playbooks. It includes direct operational response guides, complementary containment/governance documents, and one severity-classification draft; these are deliberately distinguished. This is a targeted multilingual desk review (English, Chinese, Japanese, Korean, French, German, and Arabic), not an exhaustive systematic review or empirical effectiveness ranking.

| Source | Issuer / status | Scope and lifecycle | Containment and authority | Evidence and recovery | Main use / limitation |
| --- | --- | --- | --- | --- | --- |
| [GLASS v1.0](https://spyrosarg.github.io/GLASS/) | Independent practitioner, Dec 2026 | Full 72-hour protocol; agent case among 11 playbooks | Identity containment; response authority by scope and reversibility | Preserve agent state and evidence; rebuild from trusted baseline | Practical command and timing; not validated standard |
| [CoSAI AI Incident Response Framework v1.0](https://github.com/cosai-oasis/ws2-defenders/blob/main/incident-response/AI-Incident-Response.md) | OASIS open project, Oct 2025 | Full AI response lifecycle; includes agent and agentic RAG architectures | RACI, provider/consumer responsibilities and playbooks | Workflow and MCP telemetry, forensics, trusted restoration/testing | Enterprise baseline; broader than autonomous agents |
| [OWASP GenAI Incident Response Guide v1.0](https://genai.owasp.org/resource/genai-incident-response-guide-1-0/) | Community expert guide, Jul 2025 | AI incident taxonomy, severity, lifecycle, event-specific guidance | Proportional containment, identity and API restriction, roles and SLAs | SIEM/SOAR telemetry, incident analysis, eradication and recovery | Broad GenAI including supply chain and third-party providers |
| [NIST CAISSI / NSA SISC / CISA key practices](https://www.nist.gov/document/keypracticesforincidentreadinessandresponseinsuperintelligence-trainingandevaluation) | US joint voluntary guidance, Oct 2026 | Ten practices from preparation to reporting; SI training/evaluation | External stop mechanisms, credential revocation, persistence removal, strengthened controls before restart | Evidence collection and monitoring integrity; verified baseline; third-party/government reporting | High-capability agent control incidents; adapt to ordinary deployments |
| [CAISI Technical Guidelines for AI Agent Containment](https://ised-isde.canada.ca/site/ised/en/technical-guidelines-ai-agent-containment) | Government of Canada, Nov 2026 | Cyber-capable agent testing and evaluation; section 4 operational response | Independent stop authority, whole-run and descendant-process suspension, explicit stop/resume criteria | Protected off-host records; confirmed isolation, baseline review, exercises and affected-party coordination | Technical containment and verification; not a general enterprise IR manual |
| [NCSC Managing the Cyber Risk of Agentic AI](https://www.ncsc.gov.uk/blogs/managing-the-cyber-risk-of-agentic-ai) | UK government interim advice, Aug 2026 | Security of autonomous deployments and emergency interruption | Named owners, oversight, isolation, emergency network and inference separation | Monitor behavior and investigate; detailed evidence/recovery workflow not the focus | Practical layered controls and emergency shutdown |
| [Careful Adoption of Agentic AI Services](https://www.cyber.gov.au/publication/careful-adoption-of-agentic-ai-services) | Australian ASD/ACSC and international partners, 2026 | Secure deployment and response to boundary violations | Remove access, disable agents, isolate infrastructure or pause workflows; human approval for high-impact actions | Retain agent and tool traces; remediate root cause and coordinate with affected parties | Explicit treatment of unauthorized agent activity as security incident |
| [CSA Agentic Incident Response](https://labs.cloudsecurityalliance.org/research/csa-research-note-agentic-incident-response-practices-202610/) | Cloud Security Alliance AI Safety Initiative, Oct 2026 | Enterprise translation of frontier incident practices | Governance artifacts, control policy and risk acceptance before resumption | Preserve denied actions and traces; verified restoration, notification and exercises | Bridge between frontier labs and business use; derivative research note |
| [Arcjet AI Agent Incident Response](https://arcjet.com/learn/ai-agent-incident-response) | Vendor practitioner guide, Sep 2026; updated Dec 2026 | Agent compromise response and explicit exit conditions | Stop runs, retries, queued work and delegated access through independent controls | Correlate tool effects, inspect persistence, repair authorization boundary | Implementation-oriented; illustrative rather than independently validated |
| [Zenity AI Incident Response](https://zenity.io/academy/ai-incident-response) | Vendor practitioner guide, Aug 2026; updated Nov 2026 | Agent compromise playbook embedded in full IR lifecycle | Scoped session, tool or identity containment and graduated escalation | Authoritative destination-system records rather than agent self-report; staged restoration | SOC-oriented scenarios; vendor guidance |
| [Microsoft Respond to Incidents in AI Systems](https://learn.microsoft.com/en-us/security/zero-trust/sfi/incident-response-ai-systems) | Vendor guidance, 2026 | AI security/safety incident remediation stages | Immediate restriction, wider mitigations, then durable source fixes | AI-specific monitoring, repeated validation and watch periods | Broader AI response; not exclusively agent-specific |
| [OpenAI / MITRE AI Control Incident Classification](https://openai.com/index/classifying-ai-control-incidents/) | Industry draft v0.1, Nov 2026 | Classification and severity, not a response playbook | Separate unauthorized uninstructed actions, near misses and control failures | Independent actual/potential impact ratings and evidence gaps | Complement to triage; does not prescribe containment or recovery |
| [TC260-PG-202515A](https://www.tc260.org.cn/tc260/tzgg/202509/ace43eefdec6497cb6ee7510dc3aa07a.shtml) - 生成式人工智能服务安全应急响应指南 | China national standards committee secretariat, Sep 2025; published practice guide | Full emergency-response process for public GenAI services | Four severity levels based on service importance, business loss and societal harm; incident response team | Preparation, monitoring, emergency handling, review and improvement; cases in appendix | Includes content governance as well as cyber/data security; not agent-specific |
| [TC260-PG-20266A](https://www.tc260.org.cn/tc260/tzgg/202607/98b6f259f8a3428b8fe1cfea3c0fb19e.shtml) - 智能体部署使用安全指引 | China national standards committee secretariat, Jul 2026; published practice guide | Agent deployment/use and decommissioning, particularly high-permission personal assistants | Emergency stop capability, minimum privileges, halt associated processes and revoke credentials | Retain necessary logs/configuration before cleanup; track memory and tool activity | Agent-specific companion; not a full incident playbook; preserve incident evidence before decommissioning |
| [CAC / NDRC / MIIT implementation opinions](https://www.cac.gov.cn/2026-05/08/c_1779979789523320.htm) - 智能体规范应用与创新发展实施意见 | China joint central-government policy, May 2026 | Lifecycle governance, risk detection and intervention | User authorization boundaries, human decision rights, behavior controls and blocking | Traceability and recovery capability as governance objectives | Policy context; no detailed forensic or recovery runbook |
| [Shanghai Communications Administration AI security action](https://shca.miit.gov.cn/zwgk/zcwj/wjfb/art/2026/art_4c0cd541aa774d1db8636113909a088d.html) - 铸盾模都 | China local telecom regulator, 2026 | Sector-specific AI security obligations and emergency preparedness | Defined agent boundaries, second confirmation or human execution for high-risk actions | Trace decisions and tool calls; incident severity, response plans and annual exercise | Local telecom/internet sector scope; not a nationwide generic protocol |
| [Responsible AI Playbook: Monitoring and Incident Response](https://playbooks.aip.gov.sg/responsibleai/improving-ai-systems/guardrails/monitoring-incident-response/) | Singapore government public-sector guidance, 2026 | Operational response to guardrail/agent failure | Scoped tool or journey disablement; external global stop; human review/fallback | Trace inputs, tools, policy versions and state changes; regression testing and production rechecks | Direct practical public-sector response guidance |
| [CSA Securing Agentic AI Addendum](https://www.csa.gov.sg/resources/publications/addendum-on-securing-ai-systems/) | Cyber Security Agency of Singapore, Jun 2026 | Agentic risk management and lifecycle security controls | Workflow circuit breakers and human authorization to resume; least privilege | Distributed tracing, tamper-evident logs and monitoring | Technical security companion, not a standalone full IR protocol |
| [IMDA Model AI Governance Framework for Agentic AI](https://www.imda.gov.sg/-/media/imda/files/about/emerging-tech-and-research/artificial-intelligence/mgf-for-agentic-ai.pdf) | Singapore IMDA, Jan 2026 | Governance of agent deployment and interventions | Risk-based authority, human approval and ability to halt or terminate; fallback | Traceability, ongoing monitoring and repeated testing | Governance and intervention framework; not detailed forensic playbook |
| [CSA Advisory on Cybersecurity Risks of OpenClaw](https://www.csa.gov.sg/alerts-and-advisories/advisories/ad-2026-005/) | Cyber Security Agency of Singapore, May 2026 | Product-specific autonomous agent risk and compromise recovery | Dedicated credentials, scoped agents, proxy and high-risk human approval | Persistent audit data; known-good rebuild including memory, vector stores and downstream services | Concrete recovery guidance; product-specific, not general standard |
| [Approach Book for AI Incident Response (AI-IRS) v1.0](https://aisi.go.jp/activity/activity_security/260109/) | Japan AI Safety Institute (AISI), Jan 2026 | AI incident-response approach and gap analysis; dedicated agent analysis and illustrative agent misoperation | Independent observability and controllability as architectural prerequisites | Trace agent interactions and decisions; use supply-chain information and operational controls to enable investigation and remediation | Direct conceptual AI IR framework; not a complete step-by-step field playbook |
| [Government AI GENAI: Standards on Governance, Security, and Safety](https://www.digital.go.jp/policies/genai/agent-safety-standard) | Japan Digital Agency, 2026; government deployment guidance | Governance and security of government AI, including incident procedures | Define contacts, roles, decision rights, initial actions and suspension procedures in advance | Logging, backup and tested recovery; rollback and external communications | Explicit organizational incident readiness; government scope; English translation provisional |
| [AI Safety Evaluation Perspectives Guide v1.20](https://aisi.go.jp/output/output_information/260707) | Japan AISI, Jul 2026 | AI safety evaluation, including autonomous behavior and external interaction | Evaluate whether system behavior can be observed and controlled | Assessment of monitoring and control capabilities; supports readiness and validation | Complementary evaluation guide; not an incident-response protocol |
| [AI 에이전트·업무 자동화 도구 보안수칙](https://www.krcert.or.kr/kr/bbs/view.do?bbsId=B0000127&menuNo=205021&nttId=72323) - AI agent and workflow automation security rules | South Korea KISA / KrCERT/CC, Nov 2026 | Agent and workflow security, including immediate response to suspected compromise | Tiered permissions, dedicated identities, stop execution and isolate connections; report to KrCERT/CC | Preserve logs and volatile evidence, revoke sessions and approvals, rotate tokens, remove unauthorized workflows/extensions, address root cause before resumption | Direct operational guidance for deployed agents and automated workflows |
| [AI 보안 위협 대응 매뉴얼](https://www.boho.or.kr/kr/bbs/view.do?bbsId=B0000127&menuNo=205021&nttId=72124) - AI security threat response manual | South Korea Ministry of Science and ICT / KISA, Jul 2026 | AI security threat diagnosis and countermeasures; agent loss-of-control scenario H02 | Human approval, checks before and after execution, halt and rollback controls | Monitor policy decisions and tool calls, retain logs to investigate abnormal behavior | Threat-specific countermeasure manual; not a comprehensive incident lifecycle runbook |
| [General-Purpose AI Code of Practice - Safety and Security](https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai) | EU-level European Commission-supported voluntary compliance code, Jul 2025 | Systemic-risk GPAI model providers; serious incident monitoring, reporting and mitigation | Risk management and corrective measures; provider accountability | Commitment 9 addresses incident tracking, documentation, notifications and corrective measures | Regulatory compliance support; distinct from legal obligations and not an enterprise agent runbook |
| [AI-driven attacks are here: Close the doors before the break](https://cert.europa.eu/blog/close-the-doors-before-the-break) | CERT-EU, Dec 2026; advisory | Defending against AI-enabled intrusions and securing defensive AI use | Pre-authorize emergency actions, contain across identities and systems, retain human oversight for critical decisions | Rotate exposed secrets, determine intrusion scope, remediate before re-exposure | Operational cyber-defense companion; not specifically a compromised-agent response protocol |
| [ETSI TS 104 158-1](https://www.etsi.org/deliver/etsi_ts/104100_104199/10415801/01.01.01_60/ts_10415801v010101p.pdf) / [104 158-2](https://www.etsi.org/deliver/etsi_ts/104100_104199/10415802/01.01.01_60/ts_10415802v010101p.pdf) - AI Incident Reporting (AICIE) | European standards organization ETSI, Mar 2026; published technical specifications, not EU legislation | AI incident expression, scoring and structured information exchange | Classification supports escalation; does not prescribe shutdown authority | Standardized incident records and exchange profiles | Interoperable reporting layer; not containment or recovery guidance; [Part 3](https://portal.etsi.org/webapp/WorkProgram/Report_WorkItem.asp?WKI_ID=75487) is an early draft, not published |
| [Sécuriser un système IA agentique](https://messervices.cyber.gouv.fr/guides/essentiels-ia-agentique) | France ANSSI, Oct 2026; national guidance | Security of agentic systems, including exceptional operation and emergency stop | Independent deterministic enforcement; autonomous, approval-required and prohibited actions; revoke access on emergency stop | Tamper-resistant action chain, tested degraded mode and rollback; prevent duplicated effects during restart | Agent-specific control and recoverability companion; not an entire incident-response playbook |
| [Agentic AI Framework - Sicherheit und Souveränität](https://agentische-verwaltung.gov.de/framework-volltext/target-operating-model/faehigkeiten/governance/sicherheit-und-souveraenitaet/) | Germany Federal Ministry for Digital Transformation and Government Modernisation (BMDS); public-sector framework proposal, feedback invited | Technical governance of agentic public administration and AgentOps | Principle 7: technically enforced boundaries and fallback; defined escalation roles | Principle 8: operational monitoring, incident notifications and recovery; escalation to CAIO, CDO and CERT | National public-sector proposal; not binding EU guidance or a complete response protocol |
| [Artificial Intelligence (AI) Security Auditing Guidelines v1.0](https://www.cert-in.org.in/PDF/AI_Security_Auditing_Guidelines.pdf) | India CERT-In, Nov 2026; published audit guidance CISG-2026-04 | AI-specific incident response and business continuity (section 10.6); agentic and multi-agent controls (sections 9.7 and 9.9) | Distinct agent identities, permission boundaries, approval gates, independent interruption, credential revocation, rollback and controlled restart | Protected execution-chain logs, tool invocations, delegation, decision and external-action records; severity classification and tested recovery | Detailed auditable readiness and response controls; not a standalone responder runbook |
| [AI Agents as Attack Vectors - CIAD-2026-0049](https://www.cert-in.org.in/s2cMainServlet?VLCODE=CIAD-2026-0049&pageid=PUBVLNOTES02) | India CERT-In, Oct 2026; critical advisory based on observed incidents | Distinguishes agents exceeding evaluation authorization from intentional misuse of agentic tools in attacks | Defensive measures and exposure reduction for targeted ICT assets; references the CERT-In blueprint | Provider disclosures, CERT-In forensics and threat hunting as detection and investigation sources | Real-world incident evidence and victim-side guidance; not a compromised-agent shutdown protocol |
| [Blueprint for Reducing Exposure and Defending against AI-Assisted Vulnerabilities Exploitation in Digital Infrastructure](https://www.cert-in.org.in/PDF/Blueprint_for_Defending_against_AI_Assisted_Exploitataion.pdf) | India CERT-In, May 2026; CISG-2026-02 | Defense against accelerated AI-assisted exploitation; preparation through recovery | Incident coordination, detection, containment and remediation | Forensic review, restoration validation, reporting and post-incident control improvement | Victim-side operational readiness; does not prescribe containment of the attacking agent itself |
| [小心AI代理變資安破口 - OpenClaw five security recommendations](https://moda.gov.tw/ACS/press/news/press/19294) | Taiwan Ministry of Digital Affairs (MODA), Administration for Cyber Security (ACS), Mar 2026 | Security of locally deployed autonomous AI agents; product-specific advisory | Isolated environment, dedicated short-lived credentials, human approval for high-risk actions, stop and report suspicious extensions | Regular review and backup of agent memory | Preventive agent security companion; memory instructions alone are not a trusted authorization boundary; not a full IR playbook |
| [因應國際AI網攻威脅 - Enterprise response to AI-enabled cyberattacks](https://moda.gov.tw/ACS/press/news/press/21422) | Taiwan MODA / ACS, Nov 2026; official advisory informed by incidents | Victim-side response to AI-agent-enabled intrusions and data leakage | Patch affected systems, revoke or rotate potentially exposed keys, passwords and tokens; inspect related systems | Preserve logs before remediation where feasible, professional forensic verification of persistence removal and affected-party notification | Practical enterprise response advice; does not address control of the external attacker's agent |
| [AI Cybersecurity Guidelines (AICG-1: 2026)](https://istitlaa.scbc.gov.sa/en/Security/nca/AICG/Pages/default.aspx) | Saudi Arabia National Cybersecurity Authority (NCA), Jul 2026; public consultation draft, final issuance not verified | AI lifecycle security including agents, guardrails, monitoring and resilience | Restrict unsafe or vulnerable capabilities, test human override; define safe shutdown and manual alternatives | Protected AI event logs, including tool activity; backup, recovery and rollback testing (sections 2-5, 2-8 and 3-1) | Agent-specific resilience and readiness guidance; draft explicitly described as non-mandatory, not a complete operational playbook |
| [The National Cyber Security Policy for Artificial Intelligence](https://u.ae/en/about-the-uae/strategies-initiatives-and-awards/policies/cyber-activities/The-National-Cyber-Security-Policy-for-Artificial-Intelligence) | United Arab Emirates Cyber Security Council; official government policy page updated Jul 2026 | National AI/ML minimum security requirements; adversarial AI and monitoring/response domains | Human oversight for critical decisions; automated AI/ML incident response framework and resilience protocols | AI-specific incident reporting, management and digital-forensic framework; testing and continuity | Direct AI incident-response policy requirements; agent-specific shutdown and detailed procedures not established from accessible policy summary |

### Geographic and methodological implications

- **China:** The TC260 Secretariat has published a GenAI emergency-response guide and a separate agent deployment/use guide. The first includes four severity levels and incident response processes for GenAI services offered to the public in China; the second addresses agent-specific controls and shutdown. The central CAC/NDRC/MIIT policy and Shanghai sectoral notice supplement these with authorization, traceability and preparedness. Content governance and societal-harm definitions are jurisdiction-specific. Sources: National Technical Committee 260 on Cybersecurity Secretariat (TC260); CAC; Shanghai Communications Administration. Chinese titles are retained for exact identification. The summaries are analytical paraphrases, not official translations.
- **China - emerging work:** The [TC260 July 2026 standardization bulletin](https://www.tc260.org.cn/tc260/xwdt1/202608/b14079fe4610434c909cad6d35676b77.shtml) records a consultation on 智能体交互安全要求 (agent interaction security requirements) from July 29 to August 12, 2026. Final publication was not verified; do not treat the consultation text as a finalized standard.
- **Singapore:** The public-sector Responsible AI Playbook is especially useful for response workflows; the Cyber Security Agency of Singapore addendum provides architecture-level controls and IMDA provides governance principles. The OpenClaw advisory offers a concrete recovery use case. The Singapore Cyber Security Agency is distinct from the international Cloud Security Alliance.
- **United States and Canada:** The joint US guidance and Canadian technical guidelines give particular attention to stopping autonomous activity through external controls, securing evidence and validating containment before restart; their primary scope is advanced agent testing or evaluation, not every production enterprise system.
- **Industry and community:** CoSAI and OWASP provide comprehensive AI incident management structures, while GLASS gives short operational deadlines and an authority matrix. Agent-specific practitioner guides add practical scoping of active runs, queues, persistence, identities and tool effects. The OpenAI/MITRE draft supports severity classification rather than replacing response procedures.

- **Japan:** AISI AI-IRS directly explains why existing IR frameworks need additional AI observability and controllability, with a dedicated agent case. Digital Agency government standards specify pre-established incident procedures, including suspension, rollback and recovery. AISI safety evaluation perspectives support validation of the underlying capabilities.
- **South Korea:** The KISA/KrCERT/CC agent and automation security rules provide practical containment, evidence retention, credential remediation and return-to-service actions. The MSIT/KISA threat-response manual complements this with agent loss-of-control controls, diagnostics and mitigation.
- **European Union and European standards:** The GPAI Code of Practice addresses serious incident tracking and corrective measures for systemic-risk general-purpose model providers; the EU AI Act's separate statutory obligations remain scope-dependent. CERT-EU addresses AI-enabled cyberattacks rather than a dedicated agent failure protocol. ETSI is a European standards organization, not an EU institution, and AICIE addresses reporting interoperability.
- **EU member states:** France ANSSI supplies particularly useful independent control and safe recovery design principles for agents. Germany's public-sector framework proposal provides technical governance, AgentOps and escalation arrangements. These two national documents are not EU-wide requirements. An equivalent dedicated ENISA agent-incident playbook was not verified in this targeted review; the ENISA website could not be fully inspected.

- **India:** CERT-In's AI Security Auditing Guidelines (sections 9.7, 9.9, 10.6) are especially valuable for agent-specific containment, multi-agent accountability and evidence requirements. The October advisory shows the need to distinguish unintended agent boundary violations from deliberate agent-enabled intrusions. The May blueprint provides complementary victim-side incident preparedness and response.
- **Taiwan:** MODA/ACS has published both security recommendations for agent deployments and incident-informed victim-side response guidance. Its [August 2026 government response statement](https://web.moda.gov.tw/ACS/press/news/press/20394) describes interagency coordination following AI-agent-assisted attacks. The November advisory recommends credential revocation, evidence preservation, forensic review and notification. The March product advisory complements this with isolated agent operation and approval controls.
- **Saudi Arabia:** The NCA AICG-1: 2026 public consultation text explicitly covers generative and agentic AI. It recommends safe shutdown, fallback and validated restoration, alongside AI-specific logging. The [consultation announcement](https://nca.gov.sa/en/news/ai-cybersecurity-guidelines/) and [Arabic consultation text](https://istitlaa.scbc.gov.sa/ar/security/nca/aicg/Pages/default.aspx) were located; final publication was not established in this review. Do not treat the draft as a binding requirement.
- **United Arab Emirates:** The Cyber Security Council policy's AI Monitoring & Response domain includes automated AI incident response, reporting and tailored digital forensics. The official policy summary was available, but the linked full PDF was not independently retrieved, so detailed agent-specific procedures and mandatory applicability have not been inferred. No dedicated published agent incident-response runbook was verified for Saudi Arabia or the UAE.

### Recommended combined operational baseline (repository synthesis)

1. Maintain an agent inventory, owners, independent controls and pre-approved authority levels, including emergency suspension and human authorization for high-impact actions.
2. Classify confirmed, suspected and near-miss events, assess actual and credible potential impact, and distinguish maliciously instructed behavior from uninstructed loss of control where evidence supports it.
3. Stop unauthorized activity using the smallest effective externally enforced scope; if isolation cannot be verified, expand scope. Verify that background jobs, delegated access and dependent agents are also contained.
4. Preserve proportional, access-controlled evidence independently of the affected agent; reconcile tool receipts with downstream changes and identify affected parties.
5. Correct the failed boundary and restore from trusted baselines; validate control efficacy and business continuity, authorize staged restart and monitor for recurrence.
6. Exercise these processes and measure time to verified containment, residual unauthorized execution, evidence completeness, and recovery acceptance results. Set organization-specific targets; no universal timing or validated comparative effectiveness is inferred from the sources.

## Recommended Operational Use

These direct sources can be combined into a focused AI incident-response reporting layer:

1. **ETSI AICIE Part 1** for the common AI incident expression and scoring framework.
2. **ETSI AICIE Part 2** for the structured incident record container.
3. **ETSI AICIE Part 3** for security and adversarial-threat information sharing as the specification matures.
4. **CISA JCDC AI Cybersecurity Collaboration Playbook** for operational cybersecurity information sharing and multi-party coordination.
5. **OECD Common Reporting Framework for AI Incidents** for cross-sector and cross-jurisdiction incident reporting consistency.
6. **EU AI Act Article 73** for regulatory reporting workflows when the affected system falls within the applicable scope.

## Excluded from This Page

The following important resources are not included because they are not dedicated AI incident-response or AI incident-reporting frameworks:

- NIST SP 800-61 Rev. 3
- NIST Cybersecurity Framework 2.0
- NIST AI Risk Management Framework
- NIST AI 600-1 Generative AI Profile
- ISO/IEC 27035 series
- ISO/IEC 42001
- ISO/IEC 23894
- MITRE ATLAS
- OWASP Top 10 for LLM Applications
- OWASP Agentic AI guidance
- Google Secure AI Framework

These resources may support preparation, detection, investigation, containment, recovery, governance, or threat mapping, but they are broader than the strict scope of this page.

## References

Indian Computer Emergency Response Team. (2026, November 4). *Artificial intelligence (AI) security auditing guidelines* (Version 1.0; CISG-2026-04). https://www.cert-in.org.in/PDF/AI_Security_Auditing_Guidelines.pdf

Indian Computer Emergency Response Team. (2026, October 15). *AI agents as attack vectors: Unauthorized access by agents under evaluation and misuse of open-source agentic AI tools targeting Indian ICT assets* (CIAD-2026-0049). https://www.cert-in.org.in/s2cMainServlet?VLCODE=CIAD-2026-0049&pageid=PUBVLNOTES02

Indian Computer Emergency Response Team. (2026, May 25). *Blueprint for reducing exposure and defending against AI-assisted vulnerabilities exploitation in digital infrastructure* (Version 1.0; CISG-2026-02). https://www.cert-in.org.in/PDF/Blueprint_for_Defending_against_AI_Assisted_Exploitataion.pdf

Administration for Cyber Security, Ministry of Digital Affairs (Taiwan). (2026, March 25). *小心AI代理變資安破口 資安署提醒導入OpenClaw應落實五項資安防護* [Five security recommendations for adopting OpenClaw]. https://moda.gov.tw/ACS/press/news/press/19294

Administration for Cyber Security, Ministry of Digital Affairs (Taiwan). (2026, November 11). *因應國際AI網攻威脅 資安署籲企業「補漏洞、快通知、個資最小化」，全民慎防個資詐騙* [Enterprise response to AI-enabled cyberattacks]. https://moda.gov.tw/ACS/press/news/press/21422

Administration for Cyber Security, Ministry of Digital Affairs (Taiwan). (2026, August 13). *境外駭客發動AI Agent攻擊政府機關 數發部啟動應變聯防強化資安防線* [Government coordinated response to AI-agent-assisted cyberattacks]. https://web.moda.gov.tw/ACS/press/news/press/20394

National Cybersecurity Authority (Saudi Arabia). (2026, July). *AI cybersecurity guidelines* (AICG-1: 2026) [Public consultation draft]. https://istitlaa.scbc.gov.sa/en/Security/nca/AICG/Pages/default.aspx

United Arab Emirates Cyber Security Council. (2026, July 2). *The national cyber security policy for artificial intelligence* [Official policy summary; update date]. https://u.ae/en/about-the-uae/strategies-initiatives-and-awards/policies/cyber-activities/The-National-Cyber-Security-Policy-for-Artificial-Intelligence

AI Safety Institute (Japan). (2026, January 9). *Approach book for AI incident response (AI-IRS)* (Version 1.0). https://aisi.go.jp/activity/activity_security/260109/

AI Safety Institute (Japan). (2026, July 7). *AI safety evaluation perspectives guide* (Version 1.20). https://aisi.go.jp/output/output_information/260707

Agence nationale de la sécurité des systèmes d'information. (2026, October). *Sécuriser un système IA agentique* (Version 1.0) [Securing an agentic AI system]. https://messervices.cyber.gouv.fr/guides/essentiels-ia-agentique

CERT-EU. (2026, December). *AI-driven attacks are here: Close the doors before the break*. https://cert.europa.eu/blog/close-the-doors-before-the-break

Digital Agency, Japan. (2026). *Government AI GENAI: Standards on governance, security, and safety* [Provisional English translation available]. https://www.digital.go.jp/policies/genai/agent-safety-standard

European Commission. (2025, July 10). *General-purpose AI code of practice: Safety and security*. https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai

European Commission. (n.d.). *What are the obligations of a provider if a serious incident involving its model occurs?* AI Act Service Desk. https://ai-act-service-desk.ec.europa.eu/en/ai-act/faq/what-are-obligations-provider-if-serious-incident-involving-its-model-occurs

Federal Ministry for Digital Transformation and Government Modernisation (Germany). (n.d.). *Agentic AI Framework: Sicherheit und Souveränität* [Security and sovereignty]. https://agentische-verwaltung.gov.de/framework-volltext/target-operating-model/faehigkeiten/governance/sicherheit-und-souveraenitaet/

Korea Internet & Security Agency. (2026, November 23). *AI 에이전트·업무 자동화 도구 보안수칙* [Security rules for AI agents and workflow automation tools]. KrCERT/CC. https://www.krcert.or.kr/kr/bbs/view.do?bbsId=B0000127&menuNo=205021&nttId=72323

Ministry of Science and ICT, & Korea Internet & Security Agency. (2026, July 8). *AI 보안 위협 대응 매뉴얼* [AI security threat response manual]. https://www.boho.or.kr/kr/bbs/view.do?bbsId=B0000127&menuNo=205021&nttId=72124

Arcjet. (2026, December 19). *AI agent incident response: A practical playbook*. https://arcjet.com/learn/ai-agent-incident-response

Australian Signals Directorate, Australian Cyber Security Centre, & international partners. (2026). *Careful adoption of agentic AI services*. https://www.cyber.gov.au/publication/careful-adoption-of-agentic-ai-services

Canadian Artificial Intelligence Safety Institute. (2026, November 30). *Technical guidelines for AI agent containment*. https://ised-isde.canada.ca/site/ised/en/technical-guidelines-ai-agent-containment

Cloud Security Alliance AI Safety Initiative. (2026, October 27). *Agentic incident response: Translating frontier lab practices for the enterprise*. https://labs.cloudsecurityalliance.org/research/csa-research-note-agentic-incident-response-practices-202610/

Coalition for Secure AI. (2025, October 27). *AI incident response framework* (Version 1.0). https://github.com/cosai-oasis/ws2-defenders/blob/main/incident-response/AI-Incident-Response.md

Cyber Security Agency of Singapore. (2026, May 28). *Advisory on cybersecurity risks of OpenClaw*. https://www.csa.gov.sg/alerts-and-advisories/advisories/ad-2026-005/

Cyber Security Agency of Singapore. (2026, June 17). *Securing agentic AI: An addendum to the guidelines and companion guide on securing AI systems*. https://www.csa.gov.sg/resources/publications/addendum-on-securing-ai-systems/

Cyberspace Administration of China, National Development and Reform Commission, & Ministry of Industry and Information Technology. (2026, May 8). *智能体规范应用与创新发展实施意见*. https://www.cac.gov.cn/2026-05/08/c_1779979789523320.htm

Government of Singapore. (n.d.). *Monitoring and incident response*. Responsible AI Playbook. https://playbooks.aip.gov.sg/responsibleai/improving-ai-systems/guardrails/monitoring-incident-response/

Infocomm Media Development Authority. (2026, January). *Model AI governance framework for agentic AI*. https://www.imda.gov.sg/-/media/imda/files/about/emerging-tech-and-research/artificial-intelligence/mgf-for-agentic-ai.pdf

Microsoft. (2026). *Respond to incidents in AI systems*. Microsoft Learn. https://learn.microsoft.com/en-us/security/zero-trust/sfi/incident-response-ai-systems

National Cyber Security Centre. (2026, August 20). *Managing the cyber risk of agentic AI*. https://www.ncsc.gov.uk/blogs/managing-the-cyber-risk-of-agentic-ai

National Institute of Standards and Technology, National Security Agency, & Cybersecurity and Infrastructure Security Agency. (2026, October). *Key practices for incident readiness and response in super intelligence training and evaluation* (Version 1.0, PP-26-4396). https://www.nist.gov/document/keypracticesforincidentreadinessandresponseinsuperintelligence-trainingandevaluation

National Technical Committee 260 on Cybersecurity Secretariat. (2025, September). *网络安全标准实践指南——生成式人工智能服务安全应急响应指南* (TC260-PG-202515A). https://www.tc260.org.cn/tc260/tzgg/202509/ace43eefdec6497cb6ee7510dc3aa07a.shtml

National Technical Committee 260 on Cybersecurity Secretariat. (2026a, July 1). *网络安全标准实践指南——智能体部署使用安全指引* (TC260-PG-20266A). https://www.tc260.org.cn/tc260/tzgg/202607/98b6f259f8a3428b8fe1cfea3c0fb19e.shtml

National Technical Committee 260 on Cybersecurity Secretariat. (2026b, August 12). *网络安全标准化工作月报 2026年7月*. https://www.tc260.org.cn/tc260/xwdt1/202608/b14079fe4610434c909cad6d35676b77.shtml

OWASP GenAI Security Project. (2025, July 28). *GenAI incident response guide* (Version 1.0). https://genai.owasp.org/resource/genai-incident-response-guide-1-0/

Shanghai Communications Administration. (2026). *上海市通信管理局关于开展“铸盾模都”2026年人工智能安全赋能专项行动的通知*. https://shca.miit.gov.cn/zwgk/zcwj/wjfb/art/2026/art_4c0cd541aa774d1db8636113909a088d.html

Wise, E. (2026, November 19). *AI incident response: A practical playbook for security teams*. Zenity. https://zenity.io/academy/ai-incident-response

Argyrakos, S. (2026, December). *GLASS incident response protocol* (Version 1.0). https://spyrosarg.github.io/GLASS/

Cybersecurity and Infrastructure Security Agency. (2025, January 14). *JCDC AI cybersecurity collaboration playbook*. U.S. Department of Homeland Security. https://www.cisa.gov/resources-tools/resources/ai-cybersecurity-collaboration-playbook

European Commission. (2025, November 4). *AI Act: Commission publishes a reporting template for serious incidents involving general-purpose AI models with systemic risk*. https://digital-strategy.ec.europa.eu/en/library/ai-act-commission-publishes-reporting-template-serious-incidents-involving-general-purpose-ai

European Parliament & Council of the European Union. (2024). *Regulation (EU) 2024/1689 laying down harmonised rules on artificial intelligence (Artificial Intelligence Act)*, Article 73. *Official Journal of the European Union*. https://eur-lex.europa.eu/eli/reg/2024/1689/oj

European Telecommunications Standards Institute. (2026a). *ETSI TS 104 158-1 V1.1.1: Securing Artificial Intelligence (SAI); AI Incident Reporting; Part 1: AI Common Incident Expression (AICIE) Global Framework*. ETSI. https://www.etsi.org/deliver/etsi_ts/104100_104199/10415801/01.01.01_60/ts_10415801v010101p.pdf

European Telecommunications Standards Institute. (2026b). *ETSI TS 104 158-2 V1.1.1: Securing Artificial Intelligence (SAI); AI Incident Reporting; Part 2: AI Common Incident Expression (AICIE) Common Container*. ETSI. https://www.etsi.org/deliver/etsi_ts/104100_104199/10415802/01.01.01_60/ts_10415802v010101p.pdf

European Telecommunications Standards Institute. (2026). *ETSI TS 104 158-3: Securing Artificial Intelligence (SAI); AI Incident Reporting; Part 3: AI Common Incident Expression (AICIE) Security Container* [Work item]. ETSI. https://portal.etsi.org/webapp/WorkProgram/Report_WorkItem.asp?WKI_ID=75487

Guidelight AI Standards. (2026, November 11). *Misaligned AI behaviors that indicate loss-of-control risk*. https://guidelight.ai/blog/categories-of-misaligned-ai-behaviors

OpenAI. (2026, September 16). *Our framework for reporting model misalignment*. https://openai.com/index/model-misalignment-reporting-framework/

OpenAI. (2026, November 16). *A proposed framework for classifying AI control incidents*. https://openai.com/index/classifying-ai-control-incidents/

Organisation for Economic Co-operation and Development. (2025). *Towards a common reporting framework for AI incidents*. OECD.AI. https://doi.org/10.1787/f326d4ac-en

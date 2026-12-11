# AI for Cyber Defense and Agentic SOC Frameworks

## Overview

This page covers open frameworks and research that apply AI and AI agents to defensive security operations while preserving human accountability, traceability, and operational control.

The core operational frameworks are:

1. **Agentic Threat Hunting Framework (ATHF)** - a structured framework for repeatable, evidence-based threat hunting.
2. **Agentic Detection Engineering Framework (ADEF)** - a lifecycle and durable-memory layer for developing, governing, tuning, and retiring detection rules.
3. **IAPS Detection-in-Depth for Offensive Cyber Agents** - an ecosystem-level approach combining novel agent detection mechanisms with existing defensive telemetry.
4. **Differential Access for Cyber-Capable Models** - a policy and operational approach for providing advanced cyber-capable AI preferentially or more safely to defenders while limiting misuse risk.

Together, these concepts provide a continuum from threat hypothesis to governed production detection and from local SOC operations to broader agentic threat detection and disruption.

```text
Threat intelligence or anomaly
        ↓
ATHF threat hunt
        ↓
Validated and repeatable signal
        ↓
ADEF detection promotion
        ↓
Production detection
        ↓
Detection-in-depth enrichment
        ↓
Governance, triage, sharing, tuning, and response
```

## 1-3. ATHF and ADEF operational frameworks

The canonical operational lifecycle, LOCK and FORGE definitions, comparison, journals and promotion criteria are maintained in [Detection Engineering: ATHF and ADEF](https://github.com/yuval14/Cybersecurity-Detection-Engineering/blob/main/Threat-Hunting-Frameworks/Agentic-Threat-Hunting-and-Detection-Engineering-Frameworks.md). Update that document rather than maintaining a second copy here.

## 4. Offensive Cyber Agent Detection-in-Depth

IAPS argues that offensive cyber agents may create a detection gap because they combine autonomous tool use, rapid adaptation, scale, and low-cost iteration. Traditional EDR, NDR, identity, SIEM, and threat-intelligence controls remain necessary, but defenders may need additional layers designed specifically for agentic activity.

For the operational mechanisms, telemetry and assessment workflow, see [Offensive Cyber Agent Detection-in-Depth](https://github.com/yuval14/Cybersecurity-Detection-Engineering/blob/main/AIDAF-Adversarial-AI-Detection-and-Assessment-Framework/Offensive-Cyber-Agent-Detection-in-Depth.md). For SOC-specific monitoring and protocol detection, use [Agentic SOC Detection](https://github.com/yuval14/Cybersecurity-Detection-Engineering/blob/main/Agentic-SOC-Detection/README.md).

### Interpreting evidence of agent activity

ThreatDefence's [Agentic Attack Detections](https://github.com/ThreatDefence/agentic-attack-detections) (MIT license) groups detection rules into three categories: framework-specific signals, behaviors associated with AI agents, and intrusion activity common to human and automated operators. The repository also includes sourced indicators, cloud decoys and synthetic test traffic.

For SOC triage, distinguish evidence of tool use from evidence of autonomy. A framework signature can help identify a tool. Establishing which actions an agent selected independently requires additional evidence, such as execution records and human approval logs. Synthetic test traffic can verify a rule match but cannot establish its false-positive rate in production.

## 5. Differential Access for Cyber-Capable Models

IAPS proposes **differential access** as a way to shape access to advanced cyber-capable AI so that defenders can benefit from the capability while risks from unrestricted offensive use are reduced.

The security objective is not simply to give defenders a more powerful model. Differential access should combine identity, authorization, capability limits, telemetry, evaluation, and governance.

### Defensive use cases

- Vulnerability discovery and prioritization
- Secure code review
- Detection engineering
- Threat hunting
- Malware analysis
- Incident triage
- Attack-path analysis
- Cyber-range testing
- Rapid remediation support

### Security requirements

| Requirement | Rationale |
| --- | --- |
| Verified organizational and user identity | Advanced capability should be attributable to approved defenders |
| Purpose-bound access | Access should be tied to defined defensive missions or use cases |
| Scoped tools and targets | Prevent model capability from silently expanding into unrestricted offensive use |
| Strong logging and provenance | Preserve prompts, tool calls, targets, actions, and approvals |
| Cyber-capability evaluation | Measure both defensive value and offensive misuse potential |
| Independent containment | High-capability models should not be able to bypass network, target, or tool boundaries |
| Tiered access | More capable models or tools may require stronger assurance and oversight |
| Abuse detection and revocation | Misuse signals should trigger investigation, step-up controls, suspension, or revocation |
| Post-deployment monitoring | Capability and behavior can change with tools, scaffolding, memory, and model updates |

### SOC interpretation

Differential access can be integrated with zero trust:

```text
Verified defender identity
  -> approved defensive purpose
  -> scoped cyber-capable model
  -> approved tools and target set
  -> policy gate
  -> monitored action
  -> evidence and review
```

## 6. Adoption considerations

Operational detection adoption, quality gates, validation and ongoing assurance are maintained in [Detection Assurance](https://github.com/yuval14/Cybersecurity-Detection-Engineering/blob/main/Detection-Assurance/README.md). AI-specific authorization and control requirements remain below.

## 7. Security and assurance assessment

Agentic SOC frameworks introduce additional security risks because AI assistants may access threat intelligence, detection logic, telemetry schemas, incident context, sensitive evidence, and operational tooling.

Required controls should include:

- Least-privilege access to repositories, SIEM exports, case data, and MCP tools.
- Read-only access by default.
- Explicit approval before rule creation, modification, deployment, suppression, or retirement.
- Provenance for intelligence, prompts, tool calls, generated queries, recommendations, and approvals.
- Validation of external threat-intelligence content against prompt injection and malicious instructions.
- Schema validation and semantic testing, not syntax validation alone.
- Separation of duties between authoring, testing, approval, and production deployment.
- Protection of detection logic and telemetry schemas as sensitive defensive information.
- Signed commits, branch protection, peer review, and auditable change management.
- Monitoring for poisoned journals, fabricated evidence, manipulated performance metrics, and automation bias.
- Independent testing of agent recommendations before production use.
- Defined rollback, kill-switch, and manual operating procedures.
- Default-deny egress and explicit target allowlists for offensive-cyber evaluation workloads.
- Independent containment controls that remain effective if the model or agent acts unexpectedly.

## 8. Limitations

- A syntactically correct rule may still be operationally ineffective.
- AI-generated detections may reflect incomplete telemetry or invalid assumptions.
- Historical backtesting does not guarantee future effectiveness.
- ATT&CK coverage counts can create false confidence if data quality and rule reliability are not considered.
- Institutional memory is useful only when journals are accurate, maintained, and protected from unauthorized modification.
- The ATHF-to-ADEF hunt-promotion bridge should be treated according to its implemented status rather than its planned architecture.
- Human approval does not eliminate automation bias; reviewers require sufficient time, evidence, and expertise.
- Agent identifiers and provider-origin evidence can improve confidence but do not eliminate identity theft, implementation defects, or attribution uncertainty.
- Differential access can reduce misuse risk but cannot by itself guarantee that powerful cyber capability remains defensive.

## 9. Relationship to other repositories

- Detection Engineering is the canonical operational owner for ATHF and ADEF; this repository retains AI governance, security and assurance context.
- The [Cybersecurity Detection Engineering](https://github.com/yuval14/Cybersecurity-Detection-Engineering) repository implements detection-in-depth concepts as AIDAF, hunting scenarios, and SIEM correlations.
- The [AI Security Tooling](https://github.com/yuval14/AI-Security-Tooling) repository may reference CLI, MCP, skills, schema-validation, cataloging, and workbook capabilities as technical tooling.

## Vulnerability operations under AI-accelerated discovery

CSA's [VulnOps operating model](https://cloudsecurityalliance.org/artifacts/the-vulnops-operating-model) addresses vulnerability management under higher discovery volumes. Track elapsed time from confirmed vulnerability to verified remediation, and the age of the high-priority backlog. Define the clock start, priority criteria, and verification evidence before comparing teams or reporting trends.

## 10. RACE-SOC - Risk-constrained evaluation of multi-agent SOCs

RACE-SOC (Risk-Constrained Auditable Coordination Evaluation for LLM-Based Multi-Agent Security Operations) is a research framework for evaluating the quality, safety, coordination, and resource cost of LLM-based SOC configurations.

- Measures critical alert retention, false-positive reduction, action correctness, evidence support, unsupported claims, unsafe outputs, disagreement, and false consensus.
- Compares single-agent and multi-agent configurations using deterministic evaluation rather than relying exclusively on an LLM judge.
- Uses scenarios derived from AIT-ADS, LANL, CSIC2010, UNSW-NB15, and CICIDS2017.
- Supports risk-adjusted configuration selection and token-cost analysis.

**Security interpretation:** Treat this framework as a complementary evaluation baseline, not as proof of adversarial resilience. Extend evaluation with indirect prompt injection through telemetry, cross-agent compromise propagation, unauthorized tool use, recursive resource consumption, operational impact, containment, and recovery. These are proposed extensions, not validated RACE-SOC capabilities.

**Research resources**

- [Peer-reviewed paper](https://www.techscience.com/cmc/v90n1/70075/html)
- [Research artifact on GitHub](https://github.com/estigeralynhbettin-eng/RACE-SOC-CMC-artifact)
- [Research artifact on Zenodo](https://doi.org/10.5281/zenodo.21264368)

Independent reproduction of the reported results and artifact-version compatibility have not been verified by this repository.

## References

Lv, Y., & Wang, C. (2027). RACE-SOC: Risk-constrained auditable coordination evaluation for LLM-based multi-agent security operations. *Computers, Materials & Continua, 90*(1). https://doi.org/10.32604/cmc.2026.088835

Covino, C., Kraprayoon, J., & Mittelsteadt, M. (2026, April 30). *Advancing America's cyber strategy with differential access*. Institute for AI Policy and Strategy. https://www.iaps.ai/research/advancing-americas-cyber-strategy-with-differential-access

Mittelsteadt, M., Kraprayoon, J., Staes-Polet, R., Galeev, O., Wehner, J., Covino, C., & Ee, S. (2026, May 19). *Detecting offensive cyber agents: A detection-in-depth approach*. Institute for AI Policy and Strategy. https://www.iaps.ai/research/detecting-offensive-cyber-agents

Nebulock Detection Engineering and Threat Hunting Team. (2026, July 28). *Agentic detection engineering framework: Durable memory for detections*. Nebulock. https://nebulock.io/blog/agentic-detection-engineering-framework

Nebulock, Inc. (2026). *Agentic detection engineering framework* [Computer software]. GitHub. https://github.com/Nebulock-Inc/agentic-detection-engineering-framework

Nebulock, Inc. (2026). *Agentic threat hunting framework* [Computer software]. GitHub. https://github.com/Nebulock-Inc/agentic-threat-hunting-framework

ThreatDefence. (n.d.). *Agentic attack detections* [Computer software]. GitHub. Retrieved December 11, 2026, from https://github.com/ThreatDefence/agentic-attack-detections

## Related research reference: PAARA

- [Kumar (2026), PAARA - bibliographic reference](../AI-Agent-Security/PAARA-Permission-Aware-Retrieval-and-Agent-Risk-Assessment.md). Editorial cross-reference; consult the original publication for details.

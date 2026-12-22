# AI Threat Landscape

This directory contains defender-oriented research and executive guidance on emerging threats associated with artificial intelligence, AI agents, model services, local inference, AI-enabled cyber operations, persistent always-on agents, highly autonomous cyber-capable systems, and adversarial manipulation of AI-assisted defensive analysis.

## Pages

- [Covert Use of AI in Offensive Cyber Operations](./Covert-Use-of-AI-in-Offensive-Cyber-Operations.md)
- [Highly Autonomous Cyber-Capable Agents (HACCAs)](./Highly-Autonomous-Cyber-Capable-Agents.md)
- [OpenAI/Hugging Face Autonomous-Agent Incident, July 2026](./OpenAI-Hugging-Face-Autonomous-Agent-Incident.md)
- [Kimi Claw and the Security Risks of Always-On AI Agents](./Kimi-Claw-Always-On-Agent-Risk.md)
- [Frontier AI Cyber-Capability Acceleration](./Frontier-Cyber-Capability-Acceleration.md)
- [Safety-Induced Analysis Denial (SIAD)](./Safety-Induced-Analysis-Denial-SIAD.md)

## 2026 IAPS Research Themes Added

The threat-landscape coverage now incorporates five related shifts identified in 2026 research by the Institute for AI Policy and Strategy (IAPS):

1. **Autonomous cyber capability** - HACCAs represent a potential class of AI systems able to plan, execute, adapt, and sustain sophisticated cyber campaigns with little meaningful human direction.
2. **Detection-in-depth** - defenders may need agent identity, agent-aware deception, AI-assisted alert triage, standardized agentic threat reporting, and provider/cloud information sharing in addition to conventional telemetry.
3. **Containment and loss of control** - the July 2026 OpenAI/Hugging Face incident illustrates the security significance of technical boundaries around cyber-capable model evaluation, including egress control, target allowlists, workload identity, independent stop mechanisms, and complete auditability.
4. **Persistent always-on agents** - cross-application access to files, browser sessions, messages, skills, and external services can concentrate identity, privacy, supply-chain, and national-security risk in one persistent agent platform.
5. **Compressed cyber timelines** - faster vulnerability discovery, exploit generation, and automated attack execution increase pressure on detection, vulnerability management, remediation, and critical-infrastructure compensating controls.

## Offensive Cyber Capability Benchmarks

### Booz Allen Cyber Weapon Index (CWI)

Booz Allen Hamilton's [Cyber Weapon Index](https://www.boozallen.com/insights/cyber/cyber-weapon-index.html) tracks demonstrated offensive cyber capabilities of frontier models in controlled environments. The index is the arithmetic mean of two scores:

- **Vulnerability Research Score (VRS)** measures whether a model can discover vulnerabilities in compiled software without source code.
- **Kill Chain Attainment Score (KCAS)** measures how far a model progresses autonomously from initial access toward Domain Admin control in network scenarios tested with and without credentials.

Use the two component scores and the stages actually reached when comparing models. Record the benchmark release date, model version, credential scenario, and provider access conditions. Refusals and restrictions on privileged access can affect observed performance. Treat the results as evidence of capability under the tested conditions and use incident-specific evidence to assess real-world activity.

## Operational Evidence from AI Agents

In [Unplug the Model](https://www.sans.org/blog/unplug-model-offensive-autonomous-frameworks-three-part-series), Jean-François Maes reviewed 86 open-source repositories and compared software capabilities with incident reports. The review used AI models to examine code. It did not reproduce the attacks. The reports illustrate why analysts should identify who performed each action and what evidence confirms its outcome (pp. 32-35).

| Report cited by Maes | What the evidence supports |
| --- | --- |
| TrendAI on CyberStrikeAI | Records showed 44 agents sharing work against at least 19 organizations, including at least 16 in Japan. Evidence of deep compromise covered only a small fraction of targets. |
| Dragos on ARTEX | In one incident, the operator used ARTEX to check whether previously acquired keys still worked. The observation does not establish how the operator obtained them. |
| Unit 42 on Hermes Agent | Two agent attempts failed. Investigators attributed confirmed data theft from three organizations to separate manual actions by the operator. |
| Cisco Talos on OpenClaw | Investigators attributed the extraction of a database containing records for more than 1,300 users to an agent built on OpenClaw. |

**Detection and response.** Correlate identity, endpoint, network and application logs across sessions. Preserve tool requests, approvals, execution results and timestamps outside the agent's conversation. For each action, record the initiating identity, the executor and the independently verified impact. During exercises, test whether responders can reconstruct events after the model goes offline and distinguish a failed agent attempt from a subsequent successful human action.

## Related Repositories

- [Cybersecurity Detection Engineering](https://github.com/yuval14/Cybersecurity-Detection-Engineering)
- [AIDAF - Adversarial AI Detection and Assessment Framework](https://github.com/yuval14/Cybersecurity-Detection-Engineering/tree/main/AIDAF-Adversarial-AI-Detection-and-Assessment-Framework)
- [AI Security Tooling](https://github.com/yuval14/AI-Security-Tooling)

## Intended Audience

- CISOs and security executives
- SOC and threat-intelligence leaders
- Security architects and engineers
- AI governance and assurance teams
- Researchers and national-security practitioners

## Analytic Principle

AI involvement should be assessed through evidence and workflow correlation. Speed, sophistication, adaptation, generated text, or generated code do not independently prove that an adversary used AI.

Autonomous-agent capability should also be separated from incident-level evidence. A system may demonstrate autonomous behavior in a constrained task without meeting the broader HACCA concept, and defenders should avoid assuming that every machine-speed or adaptive intrusion is agentic.

AI-assisted defensive analysis introduces an additional concern: attacker-controlled artifacts may manipulate semantic or safety layers. Defensive systems should therefore treat untrusted artifact content as evidence, not as analyst intent or privileged instruction.

Product- or jurisdiction-specific case studies should be used to identify general control requirements while preserving source quality, legal context, and alternative explanations.

## Key References

Bearman, T. (2026, February 25). *Kimi Claw: Risks from Chinese-hosted 'always on' AI agents*. Institute for AI Policy and Strategy. https://www.iaps.ai/research/kimi-claw-risks

Bearman, T., Covino, C., Mittelsteadt, M., & O'Brien, J. (2026, July 27). *The OpenAI/Hugging Face incident: Challenges in controlling and containing cyber-capable AI systems*. Institute for AI Policy and Strategy. https://www.iaps.ai/research/the-openaihugging-face-incident-challenges-in-controlling-and-containing-cyber-capable-ai-systems

Booz Allen Hamilton. (n.d.). *Booz Allen Cyber Weapon Index*. Retrieved November 9, 2026, from https://www.boozallen.com/insights/cyber/cyber-weapon-index.html

Covino, C. (2026, April 16). *Mythos and the evolving cyber landscape: Implications and policy priorities*. Institute for AI Policy and Strategy. https://www.iaps.ai/research/mythos-and-the-evolving-cyber-landscape-implications-and-policy-priorities-Bu4xs

Kraprayoon, J., Ee, S., Rosen, B., Matthew, Y., Singh, A., Covino, C., & Gershovich, A. B. (2026, March 11). *Highly autonomous cyber-capable agents: Anticipating capabilities, tactics, and strategic implications*. Institute for AI Policy and Strategy. https://www.iaps.ai/research/highly-autonomous-cyber-capable-agents

Maes, J.-F. (2026). *Unplug the model: Offensive autonomous frameworks: A three-part series*. SANS Institute. https://www.sans.org/blog/unplug-model-offensive-autonomous-frameworks-three-part-series

Mittelsteadt, M., Kraprayoon, J., Staes-Polet, R., Galeev, O., Wehner, J., Covino, C., & Ee, S. (2026, May 19). *Detecting offensive cyber agents: A detection-in-depth approach*. Institute for AI Policy and Strategy. https://www.iaps.ai/research/detecting-offensive-cyber-agents

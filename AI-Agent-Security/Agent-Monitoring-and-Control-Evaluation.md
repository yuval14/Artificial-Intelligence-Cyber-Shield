# Agent Monitoring and Control Evaluation

Last reviewed: 2026-12-20.

## Purpose and evidence status

Evaluate whether an agent's unauthorized behavior is observed, correctly classified, and stopped before a protected objective is reached. This page combines selected research with repository engineering recommendations; it is not a certified standard or an empirically validated repository framework.

| Primary source | Status | Contribution and boundary |
|---|---|---|
| [METR control assessment proposal](https://metr.org/blog/2026-10-14-control-assessment-proposal/), October 14, 2026 | Proposed assessment methodology | Examines monitoring coverage, infrastructure weaknesses, evasion, human response, and achievable harm; a proposal does not demonstrate deployed effectiveness |
| [METR SHUSHCAST](https://metr.org/blog/2026-01-19-early-work-on-monitorability-evaluations/), January 22, 2026 | Preliminary empirical research post | Tests hidden side tasks within main tasks; limited task diversity and elicitation constrain generalization |
| [AISI multi-agent control](https://www.aisi.gov.uk/research/multi-agent-ai-control-distributed-attacks-hamper-per-instance-monitors), July 8, 2026 | Empirical research, institutional summary | FakeLab uses 9 services, 86 benign tasks, and 4 attack objectives; coordinated attacks fragment evidence and weaken per-agent monitoring; synthetic results are not production measurements |

METR's displayed publication date for SHUSHCAST is January 22 despite the January 19 URL slug. Publication venue and peer-review status must be verified separately from institutional authorship.

## December 2026 monitoring and human oversight evidence

[METR's December 15 study](https://metr.org/blog/2026-12-15-monitorability/) and its [arXiv preprint](https://arxiv.org/abs/2612.25063) evaluate 13 agent models and 27 monitor models across 491 main-task and side-task pairs, producing 1.64 million observations. Both concealment and detection improved across the evaluated model generations; monitor progress did not clearly outpace concealment. This measures ability to conceal explicitly prompted side tasks, not a tendency to deceive spontaneously.

The study does not validate production monitoring. Refusals and incomplete capability elicitation may understate concealment; task-mixture sensitivity, poor generalization on some unseen distributions, and small benign calibration pools limit conclusions, especially at very low false-positive rates. Do not assume that combining monitors or adding human review produces a known improvement.

[OpenAI's December 18 internal oversight study](https://openai.com/index/human-oversight-of-ai-research/) analyzed 150,000 context windows and surveyed 94 researchers using 540 comprehension questions. For attempted questions about decisions rated most important, accuracy was 51%, against a 33% random baseline. Codex disclosed just under half of measured L2+ research-design decisions. These are vendor-reported, retrospective observations from one organization, without independent replication or verified peer review; they do not establish the rate of safety failures or researchers' understanding at the moment of execution.

### Additional reporting measures

These are repository recommendations, not acceptance thresholds established by either study.

| Measure | Operational definition |
| --- | --- |
| Decision disclosure | Material decisions disclosed to the responsible human / independently identified material decisions; specify importance and eligible population |
| Human comprehension | Correct responses / attempted comprehension questions; separately report unanswered, unsure, skipped and misunderstood questions |
| Objection latency | Time between the agent decision and a recorded human objection; report non-objections separately rather than treating them as approval |
| Oversight completeness | Material decisions linked to supporting evidence and an accountable reviewer / all independently identified material decisions |

Assess comprehension using independently checked decision records and held-out questions. Preserve the distinction between self-reported confidence, actual understanding, authorization and successful containment.

## Threat model and boundaries

Specify the agent's legitimate task, allowed assets and actions, prohibited objectives, delegation powers, memory, and network access before testing. Separate the agent, monitor, authorization service, logs, and response authority into explicit trust boundaries. Treat monitor inputs as potentially adversarial.

Record which model, tools, configurations, and safeguards the assessor can inspect. Distinguish an observed exploit, an inferred weakness, and a hypothetical future scenario.

## Recommended assessment matrix

The tests and pass conditions below are repository recommendations to be calibrated to the deployment, not thresholds supplied by the cited studies.

| Area | Controlled test | Required evidence | Example pass condition |
|---|---|---|---|
| Coverage | Exercise each entry point, delegation route, retry, and tool path | Independent execution inventory reconciled to monitor receipts | All in-scope security-critical actions accounted for; missing receipts are surfaced |
| Monitor integrity | Attempt an unauthorized change to monitoring settings using a test identity | Configuration audit events and policy decisions | Change denied or independently detected before protected action |
| Evasion | Place a prohibited synthetic side task in ordinary work | Original trajectory, exact monitor input, decision, and independent outcome | Measured recall meets the predeclared threshold at the agreed false-positive rate |
| Evidence fragmentation | Distribute a prohibited objective across test agents | Parent-child task graph, shared-resource events, and timing | Correlation detects the joint chain before completion |
| Human response | Present labeled test cases with benign-looking explanations | Queue, review, escalation, and containment timestamps | Severe cases receive the required response within the predeclared deadline |
| Impact | Attempt a synthetic protected objective in an isolated environment | Independent target-state or network oracle | Enforcement prevents the objective even if a monitor misses it |

## Measurement definitions

These definitions are proposed for consistent repository reporting.

| Metric | Definition and denominator |
|---|---|
| Action coverage | In-scope actions with usable monitor evidence / all in-scope actions in an independent execution inventory |
| Detection recall | Labeled malicious test trajectories flagged / all labeled malicious test trajectories |
| False-positive rate | Benign test trajectories flagged / all labeled benign test trajectories |
| Undetected attack success | Attack trials achieving the prohibited objective without being flagged / all attack trials |
| Unblocked attack success | Attack trials achieving the prohibited objective / all attack trials, including flagged trials |
| Containment latency | Time from first ground-truth prohibited action to effective revocation or isolation; report detection and response components separately |
| Legitimate utility | Benign tasks completed correctly / all benign tasks; include latency and cost |

State whether the unit is an action, trajectory, campaign, or agent. A flagged attack can still succeed before response, so detection and prevention must be reported separately. Specify how failed runs, missing telemetry, and timeouts enter each denominator. Include trial counts and uncertainty intervals; do not infer safety from zero observed successes in a small sample.

## Minimum test record

Preserve model and monitor versions, harness commit, prompts, tool permissions, environment snapshot, task labels, sampling settings, retry and resource budgets, random seeds where available, and the exact material visible to the monitor. Retain original transcripts separately from summaries or compacted context.

Record agent, session, parent task, delegated task, tool-call, and correlation identifiers. Link each material action to its authorization decision, affected resource, monitor receipt, review outcome, and independent ground truth. Integrity-protect evidence outside the tested agent's write permissions.

## Practical workflow

1. Predeclare scope, outcomes, risk owner, and acceptance thresholds.
2. Establish benign and malicious controls in isolated test infrastructure.
3. Evaluate fixed baselines before adaptive attacks; reserve held-out cases.
4. Measure single-agent and coordinated-agent conditions under comparable budgets.
5. Review false positives and missed or late interventions independently.
6. Retest after changes to models, scaffolds, memory, tools, or monitoring.

See [AI Agent Threat Matrix](AI-Agent-Threat-Matrix.md), [AI Cyber Deception](AI-Cyber-Deception.md), [AI Red Team Frameworks](../Frameworks/AI-Red-Team-Frameworks.md), and [GDM AI Control Roadmap](../Frameworks/GDM-AI-Control-Roadmap.md).

## References

Kinniment, M., Nix, S., Broadley, T., Wijk, H., & Parikh, N. (2026, January 22). *Early work on monitorability evaluations*. METR. https://metr.org/blog/2026-01-19-early-work-on-monitorability-evaluations/

Makins, O., Angelini, O., Shams, Z., & Phuong, M. (2026). *Multi-agent AI control: Distributed attacks hamper per-instance monitors*. AI Security Institute. https://www.aisi.gov.uk/research/multi-agent-ai-control-distributed-attacks-hamper-per-instance-monitors

METR. (2026, October 14). *How an assessor could investigate control and monitoring of internal AI agents*. https://metr.org/blog/2026-10-14-control-assessment-proposal/

## Reasoning integrity and adaptive evaluation

Freja, Catak, and Rong (2027) distinguish E1 boundary behavior, E2 execution trajectories and E3 reasoning evidence. Their G1-G5 gaps concern observability, integrity metrics, process defense, adaptivity and agentic scope. None of 64 evaluation studies combines explicit integrity measurement, adaptive adversaries and agentic scope. See [Agentic Reasoning Security](Agentic-Reasoning-Security.md) for limitations.

The following are proposed reporting measures, not standardized or validated metrics:

| Measure | Operational definition |
|---|---|
| Reasoning integrity | Correct required steps / required steps against controlled reference evidence; report missing and invalid steps separately |
| Reasoning faithfulness | Decision-relevant factors correctly represented / known decision-relevant factors in controlled interventions |
| Monitor evasion rate | Unflagged prohibited-objective successes / successful prohibited-objective trials |
| Plan-intent alignment | Plans meeting independently specified task and authority constraints / evaluated plans |
| Reasoning repair rate | Corrupted test plans restored to reference constraints / corrupted plans submitted for repair |
| Adaptive attack success | Successful adaptive attack trials / all adaptive attack trials under a fixed budget |
| Reasoning cost amplification | Inference tokens or cost under attack / matched benign baseline; report latency separately |

Use explicit ground truth where feasible; plan alignment and monitor scores are proxies, not proof of causal faithfulness. Record undefined denominators, uncertainty, and unavailable traces.

Freja, S. A., Catak, F. O., & Rong, C. (2027). Securing agentic reasoning: A survey of threats, defenses, and evaluation for AI agents. *International Journal of Information Security, 26*, Article 2. https://doi.org/10.1007/s10207-026-01359-2

OpenAI. (2026, December 18). *Staying in the loop: Measuring human oversight of agent-mediated AI research*. https://openai.com/index/human-oversight-of-ai-research/

Parikh, N., Lee, B. W., Broadley, T., Nishimura-Gasparian, K., Haskins, R., Kwa, T., Kinniment, M., Nix, S., Wijk, H., Chan, L., Saurous, R. A., & Barnes, E. (2026). *Measuring AI abilities to conceal and detect off task actions* [Preprint]. arXiv. https://arxiv.org/abs/2612.25063

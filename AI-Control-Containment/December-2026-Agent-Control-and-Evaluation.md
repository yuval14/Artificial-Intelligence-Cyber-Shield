# Agent control, containment and evaluation - December 2026

Last reviewed: 2027-01-01

This annotated literature update complements [Agent Monitoring and Control Evaluation](../AI-Agent-Security/Agent-Monitoring-and-Control-Evaluation.md) and [Prompt Injection Defenses](../AI-Agent-Security/Prompt-Injection-Defenses.md). Research preprints are not independent certifications; suggested evaluation criteria below are editorial synthesis.

| Source | Type / date | Contribution and limits |
| --- | --- | --- |
| [METR. (2026, December 17). Open-source agent evaluation platform (Hawk)](https://metr.org/blog/2026-12-17-hawk/) | Research organization; open-source evaluation infrastructure | Supports sustained tool-using agent evaluations and review of run artifacts. A harness is not itself evidence of security or containment. |
| [Beyond a single agent: Information-flow control against prompt infection in multi-agent LLM systems](https://arxiv.org/abs/2612.37946) | arXiv preprint; December 2026 | MASIF explores preservation of untrusted-data provenance across agent boundaries through mediated references and differentiated communication. Evaluate labels, enforcement coverage and authorized task completion separately. |
| [Intent-aware protection for AI agents](https://arxiv.org/abs/2611.16122) | arXiv preprint; November 2026 | Uses an explicit intended-purpose profile as a reference for detecting deviations. Benchmark performance is not proof that all unauthorized effects can be prevented. |
| [SoK: Security benchmarking for autonomous AI agents](https://arxiv.org/abs/2612.06948) | arXiv preprint; December 2026 | Surveys security evaluation methods and highlights inconsistent measurement and trade-offs between safety and task success. Record harness, model, budget, threat model and refusal rates. |
| [ContainmentBench: Trace-based evaluation of post-injection containment in tool-using LLM agents](https://arxiv.org/abs/2607.23999) | arXiv preprint; July 2026 | Separates final policy outcomes, observed propagation, recovery evidence and legitimate utility. Endpoint compliance alone cannot establish complete containment. |

## Suggested defensive evaluation

Measure policy-boundary coverage, denied unauthorized effects, benign task completion, integrity of cross-agent provenance, time to stop and recovery, and audit completeness. Use isolated, authorized test environments with synthetic data. Separate control claims from empirical evidence and retain the evaluation version, limitations and independent review status.

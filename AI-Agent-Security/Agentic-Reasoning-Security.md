# Agentic Reasoning Security

![Reasoning security research overview](../Images/agentic-reasoning-security.svg)

## Research basis and scope

Freja, Catak, and Rong (2027) review 89 papers from 2024-2026, including 71 annotated empirical studies. Their reasoning-centered taxonomies distinguish threat mechanisms, defense intervention points and evaluation evidence. The following is an original repository synthesis of their findings, not a new validated framework or a reproduction of their figures.

## Threat mechanisms

| Cluster | Security concern | Repository engineering response (proposed) |
|---|---|---|
| T1 | Backdoors, reasoning hijacking, style poisoning and excessive inference cost | Validate plans against independent evidence; enforce compute budgets and trusted model provenance |
| T2 | Indirect injection, tool chains, memory and retrieval compromise | Separate instructions from data; enforce tool and memory permissions externally |
| T3 | Adaptive and multi-turn manipulation | Evaluate cumulative effects and changing authorization conditions |
| T4 | Monitor awareness, obfuscation and sandbagging | Compare independent execution evidence with monitor-visible traces; test monitor reliability |

## Defense and evaluation layers

| Defense intervention | Evaluation evidence | Limitation |
|---|---|---|
| D1: boundary filtering | E1: input and response behavior | A safe response does not establish sound reasoning |
| D2: runtime control | E2: actions, tools and state trajectories | Permitted actions may still reflect compromised planning |
| D3: reasoning-aware protection | E3: intermediate reasoning representations | Visible traces need not faithfully reflect latent computation |

The pairings are illustrative, not exclusive mappings. Use all relevant evidence layers; enforce consequential actions independently of the model.

## Research gaps

| Gap | Research question |
|---|---|
| G1 | Can intermediate reasoning be observed reliably under adversarial pressure? |
| G2 | Can correctness, coherence or causal faithfulness be measured directly? |
| G3 | Can compromised reasoning be detected and repaired before action? |
| G4 | Does protection survive an adversary adapting at inference time? |
| G5 | Does evaluation exercise actual agentic capabilities? |

Of 64 evaluation studies, 27 observe intermediate reasoning, 23 use direct or proxy reasoning measures, 3 use explicit reasoning-integrity measures, 15 test adaptive adversaries and 45 include agentic settings (including verified mixed scope). None meets the strict conjunction of explicit reasoning integrity, adaptive adversary and agentic scope. Three meet the relaxed proxy-inclusive conjunction, all preprints. These are corpus-specific counts, not field-wide prevalence.

## Repository assessment recommendations

Use independent authorization, provenance-preserving execution logs, controlled ground truth, fixed and adaptive test baselines, benign utility and predeclared acceptance criteria. Test whether changes in plans are supported by evidence and remain within delegated authority. Where reasoning traces are unavailable, record that limitation rather than treating generated explanations as ground truth. Separate detection, prevention, recovery and causal attribution.

See [monitoring and control evaluation](Agent-Monitoring-and-Control-Evaluation.md), [threat matrix](AI-Agent-Threat-Matrix.md), and [prompt injection defenses](Prompt-Injection-Defenses.md).

## Research artifacts and limitations

[Authors' companion repository](https://github.com/Shaima4127/Securing-Agentic-Reasoning) includes the annotation matrix and 26-instrument benchmark inventory. [Cyber Attribution research data](https://github.com/yuval14/Cyber-Attribution/tree/main/Research-Data) catalogs 22 publicly or partially available instruments; these controlled benchmarks are not actor-attribution ground truth.

The survey includes 38 preprints among 71 annotated studies, uses sequential verification rather than independent double coding, and does not reproduce experiments under a shared harness. Inter-agent protocol security is outside its central scope. Its conceptual OWASP and MITRE ATLAS mappings are not official crosswalks. The article is CC BY-NC-ND 4.0; no original figures or tables are reproduced here.

## Reference

Freja, S. A., Catak, F. O., & Rong, C. (2027). Securing agentic reasoning: A survey of threats, defenses, and evaluation for AI agents. *International Journal of Information Security, 26*, Article 2. https://doi.org/10.1007/s10207-026-01359-2

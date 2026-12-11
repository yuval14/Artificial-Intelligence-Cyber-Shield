# When AI Checks AI: A Governance Structure for Recursive Self-Improvement

**Publisher:** SaferAI  
**Authors:** Lydia Preston (SaferAI), Malcolm Murray (SaferAI), James Ginns (Centre for Long-Term Resilience)  
**Publication date:** 3 December 2026  
**Type:** Research paper and proposed governance architecture; **not** a deployed or independently validated standard  
**Official source:** https://www.safer-ai.org/research/when-ai-checks-ai-a-governance-structure-for-recursive-self-improvement  
**Companion explainer:** https://rsi-governance.safer-ai.org/

## Research question and scope

The paper asks how organizations developing increasingly automated AI R&D systems, up to **recursive self-improvement (RSI)**, can preserve oversight and accountability when AI systems propose, implement, test and integrate changes to themselves or successor models without human approval of every step.

The authors propose **13 governance requirements** and a structure with **17 elements**, adapted from safety-critical governance practices in nuclear, aviation and financial sectors. The proposal explicitly does not endorse RSI and rejects fully human-out-of-the-loop RSI.

## Seven challenges

1. The pace of automated development outstrips human review.
2. AI evaluators may be weaker than, or share failures with, the system they supervise.
3. Closed improvement loops lack independent external reference points.
4. The model may evade oversight and may not cooperate with shutdown.
5. Some actions may cause irreversible consequences.
6. Human or institutional accountability can become unclear.
7. Competitive pressures can erode voluntary safeguards.

## Thirteen design requirements

| ID | Governance requirement (paraphrase) |
| --- | --- |
| R1 | Separate execution and assurance; use multiple decision-makers for consequential actions. |
| R2 | Apply least privilege to every component. |
| R3 | Give monitoring layers effective stops, with release harder than activation. |
| R4 | Scale control rigor with risk and require a written case for least-reversible actions. |
| R5 | Use defence in depth, including prevention of irreversible acts. |
| R6 | Place controls inline so risky actions can be blocked **before** execution. |
| R7 | Preserve technical and organizational independence of assurance. |
| R8 | Diversify evaluators across training, model families, methods and failure modes. |
| R9 | Match oversight latency to the development loop. |
| R10 | Escalate accurate signals rapidly to systems and responsible people. |
| R11 | Maintain tamper-evident, reconstructable action logs. |
| R12 | Anchor independent oversight and verifiable evidence outside the developer. |
| R13 | Assign material risks to accountable people or institutions. |

## Three oversight timescales

1. **Inline, before actions execute:** a sandboxed Research Model submits a proposed operation through an **Action Gateway**, which enforces permissions and risk tiers. A same-provider in-line monitor checks all actions; an independent cross-provider monitor checks non-routine actions and a sample of routine ones.
2. **Asynchronous, seconds later:** supervisory monitoring and internal system audit sample completed work, detect suspicious patterns and escalate.
3. **Human and external governance:** an escalation review team, board, external auditors, independent review panel and government handle consequential decisions, with a channel for whistleblowing outside ordinary management paths.

People remain **on the loop** for much of routine activity but **in the loop** for the highest-risk actions, notably creating or promoting a successor model. A model's cooperation is not necessary to enforce a stop: the gateway controls actual execution.

## Action risk tiers

| Category | Criteria | Authorization |
| --- | --- | --- |
| Blocked | Access outside the sandbox, attempts to change oversight or gateway systems, unapproved egress or credential access | Always denied |
| Tier 1 - Routine | Reversible, no sensitive asset, low exfiltration exposure | In-Line Monitor |
| Tier 2 - Significant | Sensitive assets, meaningful exfiltration exposure or hard-to-reverse work | In-Line Monitor plus Cross-Provider Monitor |
| Tier 3 - Hard or impossible to reverse | Successor creation/promotion, changes to model weights or training/evaluation, irreversible actions, elevated privileges or compute | Written risk justification, both monitors and human Escalation Review Team |

The authors propose graded stops and a freeze mechanism controlled by the Action Gateway. Releasing a freeze requires approval from the originating element and the next human review level; freezes are not automatically lifted.

## Evidence and limitations

The paper walks the architecture through **five hypothetical incidents** based on reported behaviors, not a live experiment. The authors say that three are intercepted before taking effect, one is detected by late audit, and one is **not** prevented: human reviewers approve a flawed successor model after alert fatigue. Their case-study outcomes are conceptual predictions, **not measured efficacy or demonstrated risk reduction**.

Unresolved assumptions include monitor competence and honesty; independent cross-provider access and feasibility; verification across parallel research runs; reviewer workload and alert fatigue; cost/compute overhead; and the need for enforceable external requirements. The authors explicitly state that the structure has **not yet been implemented in practice**.

## Relevance to AI Cyber Shield

**AI control and oversight:** Illustrates how model-based monitoring can supplement, but not replace, hard technical enforcement, independent assurance and accountable human decisions.

**Agent runtime containment:** The Action Gateway, sandbox separation, permission enforcement, non-cooperative stops and tamper-evident records align with the repository's agent containment and security themes.

**Governance and regulatory assurance:** Supports analysis of third-party inspection, cross-provider oversight, external evidence anchoring and risk-proportionate human authorization.

**Human factors:** The missed successor-model scenario shows that the existence of a human approval step does not guarantee meaningful oversight; workload and alert fatigue remain key residual risks.

**Research gap:** Operational validation should measure intervention latency, detection and false-positive rates, monitor independence, stop reliability, reviewer burden, recovery limits and operational overhead. These are suggested evaluation directions, not empirical results reported by the authors.

## Reference

Preston, L., Murray, M., & Ginns, J. (2026, December 3). *When AI checks AI: A governance structure for recursive self-improvement*. SaferAI. https://www.safer-ai.org/research/when-ai-checks-ai-a-governance-structure-for-recursive-self-improvement

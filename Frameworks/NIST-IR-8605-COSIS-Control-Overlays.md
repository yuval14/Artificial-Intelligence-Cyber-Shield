# NIST IR 8605 - Control Overlays for Securing SI Systems

**Publisher:** National Institute of Standards and Technology (NIST)  
**Authors:** Victoria Pillitteri; Apostol Vassilev  
**Published:** December 2026  
**Status:** Initial Public Draft (IPD), not a finalized standard  
**Public comment period:** December 11, 2026 to February 12, 2027  
**DOI:** https://doi.org/10.6028/NIST.IR.8605.ipd  
**Official PDF:** https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8605.ipd.pdf  
**Publication page:** https://csrc.nist.gov/pubs/ir/8605/ipd

## Summary

NIST IR 8605 introduces the overview and five-phase methodology for the **Control Overlays for SI Systems (COSIS)** series. The goal is to tailor, augment, and extend existing **NIST SP 800-53** security and privacy controls to address distinct cybersecurity and privacy risks arising from AI systems, rather than create an independent replacement control framework.

The draft uses the term **super intelligence (SI)**, including for predictive AI, generative AI, AI development and agentic AI. The term is attributed in a footnote to terminology directions following a September 29, 2026 executive order; it must not be read as evidence that the systems considered demonstrate superintelligence.

## The five-phase overlay methodology

| Phase | Purpose | Key output |
| --- | --- | --- |
| 1. Scope definition, assumptions and constraints | Define lifecycle, architecture, intended use, operational context and dependencies | Defined scope and constraints |
| 2. Notional risk assessment | Identify system-type-specific threats using SP 800-30, NIST AI 100-2e2025 and public threat intelligence | Threat model, risk register, lifecycle threat mapping |
| 3. Risk-to-control mapping | Map risks to SP 800-53 controls and identify coverage gaps | Risk-to-control traceability matrix |
| 4. Control tailoring | Set organizational parameters, adapt control discussions, add controls or enhancements where needed | Tailored AI control overlay |
| 5. Maintenance and evolution | Update mappings and safeguards as techniques, architectures and incidents evolve | Revised overlay |

**Important qualification:** The series' *notional* risk assessment does not explicitly estimate exploit likelihood or impact. Individual organizations remain responsible for context-specific risk assessment and implementation decisions.

## AI system classes and risks

- **Predictive AI:** training-data poisoning, backdoors, evasion/adversarial examples, model extraction, membership inference and computational-exhaustion attacks.
- **Generative AI:** prompt injection and jailbreaks, sensitive-information exposure, indirect injection via retrieval-augmented generation (RAG), and token/resource exhaustion.
- **Agentic AI:** agent/tool or skill poisoning, workflow hijacking, indirect prompt injection, and abuse of model-connected tooling and APIs. The impact may extend from manipulated outputs to unauthorized external actions, transactions or data modification.
- **Development and supply chain:** model artifacts, training pipelines, external components, provenance, lifecycle drift and integration weaknesses.

## Concrete example: SP 800-53 SC-32 (System Partitioning)

Figure 4 of the draft applies **SC-32 System Partitioning** to AI data pipelines, feature stores, model repositories, training environments, inference services and third-party integration. The adapted overlay identifies applicable lifecycle phases, maps to selected **NIST AI 100-2e2025** attack IDs, documents assumptions, and suggests tailored organization-defined parameters (ODPs) and implementation discussion. The example demonstrates risk-to-control traceability; it is not a complete reference architecture.

## Relation to other standards and documents

- **NIST SP 800-53 / SP 800-53B:** core control catalog and the overlay tailoring mechanism.
- **NIST SP 800-30:** risk-assessment method.
- **NIST AI 100-2e2025:** taxonomy of adversarial ML attacks supporting risk identification and attack-to-control mapping.
- **NIST SP 800-53A:** assessment methods for checking control implementation and effectiveness.
- **NIST AI RMF:** overarching AI risk management and trustworthiness context.
- **NIST SP 800-218A:** secure development practice profile leveraged especially by the planned IR 8605C.

The series consists of **IR 8605** (overview and methodology), **8605A** (predictive AI, IPD released with the overview), and planned **8605B** (generative AI), **8605C** (secure AI development) and **8605D** (single- and multi-agent systems). The overview indicates the series will remain in draft until all planned volumes are completed.

## Scope and limits

1. Designed to **supplement** existing cybersecurity, privacy and supply-chain risk programs, not serve as an audit compliance checklist.
2. Assumes an existing organizational risk governance program and sufficient knowledge about system architecture and intended use.
3. Developed against the SP 800-53B **moderate** control baseline as a reference point; it does **not** mandate that all organizations implement that entire baseline.
4. Does not comprehensively cover fairness, explainability, interpretability, broader safety or every aspect of trustworthy AI.
5. Requires organizational customization, additional assessment where necessary, and ongoing monitoring and updates.

## Suggested operational use

For organizations adopting AI, use the IR 8605 methodology to produce: an AI-specific system inventory and scope; a lifecycle threat model; a risk-to-control traceability matrix; tailored control statements with owners and evidence; and a recurring review of changes in model behavior, interfaces and dependencies. For agents, combine these with authorization, runtime containment, tool-integrity and human-oversight practices from complementary frameworks. These are **implementation recommendations**, not additional requirements claimed by NIST IR 8605.

## Citation

Pillitteri, V., & Vassilev, A. (2026). *Control overlays for securing SI systems: Overview and methodology* (NIST IR 8605 ipd, Initial Public Draft). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.IR.8605.ipd

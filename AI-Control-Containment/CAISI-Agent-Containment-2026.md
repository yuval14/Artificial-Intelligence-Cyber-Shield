# Technical Guidelines for AI Agent Containment

**Publisher or authors:** Canadian AI Safety Institute (CAISI)  
**Original language:** English  
**Publication date:** December 2026  
**Evidence status:** Official technical guidance  
**Primary source:** https://ised-isde.canada.ca/site/ised/en/technical-guidelines-ai-agent-containment

## Source-grounded overview

Defines containment as restricting harmful actions, preventing boundary bypass, and mitigating breaches. Three areas: security policies (least privilege, default deny, network isolation, defense in depth, observable actions, human stop), enforcement mechanisms (restricted monitored harnesses, hardened hosts and hardware-isolated VMs, controlled network access), and human procedures (authorization, preflight verification, incident handling, residual risk assessment).

## Interpretation and verification boundaries

Source describes guidelines for developing, testing and evaluating cyber-capable agents. The most restrictive measures, such as offline dependency caches, address high-risk settings; not every deployment must apply every measure. The document explicitly cautions that perfect containment is impossible.

## Relevance to AI Cyber Shield

Agent sandboxing; runtime enforcement; containment attestation and restart authorization.

## Related research areas

- [AI Agent Security](../Frameworks/AI-Agent-Security.md)
- [AI Governance and Assurance](../Frameworks/AI-Governance-and-Assurance.md)
- [SaferAI recursive self-improvement governance proposal](../Frameworks/SaferAI-When-AI-Checks-AI-RSI-Governance.md)
- [NIST IR 8605 COSIS security control overlays](../Frameworks/NIST-IR-8605-COSIS-Control-Overlays.md)

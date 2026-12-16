# UK AI Security Institute (AISI)

[AI Cyber Shield](README.md) · [Knowledge map](Knowledge-Map.md) · [AISI research agenda](https://www.aisi.gov.uk/research-agenda) · [Research catalogue](https://www.aisi.gov.uk/research) · [Institute blog](https://www.aisi.gov.uk/blog)

This directory covers the UK AI Security Institute and its collaborators. Dates follow AISI's listings. The research catalogue includes reports, preprints and joint work. Check the underlying publication for authorship and peer review status. A post and a paper about the same evaluation represent one body of evidence.

- [Cybersecurity and agent deployment](#cybersecurity-and-agent-deployment)
- [Monitoring and control](#monitoring-and-control)
- [Evaluation methods and tools](#evaluation-methods-and-tools)
- [Safety cases and governance](#safety-cases-and-governance)
- [Model integrity and alignment](#model-integrity-and-alignment)
- [Human influence and societal resilience](#human-influence-and-societal-resilience)

## Starting points

| Review question | Suggested reading |
| --- | --- |
| What should developers document before a high-stakes deployment? | The [December 2026 guidance](https://www.aisi.gov.uk/blog/towards-safer-frontier-ai-development-our-first-technical-best-practices) links to three technical practices covering monitoring, transparency about AI research automation and risk documentation. |
| What happened during the July 2026 testing incident? | Read the [incident report](https://www.aisi.gov.uk/blog/incident-report-unsanctioned-agent-behaviour-during-cyber-testing) for the sequence of events, then the [alignment investigation](https://www.aisi.gov.uk/research/alignment-investigation-of-mythos-5s-behaviour-in-uk-aisis-july-2026-security-incident) for the analysis of model behaviour. |
| How should a team assess monitoring coverage? | Start with the [monitorability review](AI-Control-Containment/UK-AISI-Evidence-Trends-AI-Monitorability.md) and the repository's [evaluation guide](AI-Agent-Security/Agent-Monitoring-and-Control-Evaluation.md). |

## Cybersecurity and agent deployment

Use controlled evaluations to compare capabilities. Check the model version, permissions, time budget and test environment before applying a result to a deployment.

### Research catalogue

| Listed date | Publication |
| --- | --- |
| Dec 1, 2026 | [Cyber Testing of GPT-6.2 Astra and GPT-6 Astra](https://www.aisi.gov.uk/research/cyber-testing-of-gpt-6-2-astra-and-gpt-6-astra) |
| Oct 23, 2026 | [Alignment Investigation of Mythos 5's behaviour in UK AISI's July 2026 Security Incident](https://www.aisi.gov.uk/research/alignment-investigation-of-mythos-5s-behaviour-in-uk-aisis-july-2026-security-incident) |
| Sep 28, 2026 | [Evaluating Whether GPT-6 Astra Performs Unsanctioned Supply-Chain Attacks](https://www.aisi.gov.uk/research/evaluating-whether-gpt-6-astra-performs-unsanctioned-supply-chain-attacks) |
| Mar 26, 2026 | [How are AI agents used? Evidence from 177,000 MCP tools](https://www.aisi.gov.uk/research/how-are-ai-agents-used-evidence-from-177-000-mcp-tools) |
| Mar 23, 2026 | [Quantifying Frontier LLM Capabilities for Container Sandbox Escape](https://www.aisi.gov.uk/research/quantifying-frontier-llm-capabilities-for-container-sandbox-escape) |
| Mar 16, 2026 | [Measuring AI Agents’ Progress on Multi-Step Cyber Attack Scenarios](https://www.aisi.gov.uk/research/measuring-ai-agents-progress-on-multi-step-cyber-attack-scenarios) |
| Feb 26, 2026 | [A multi-turn framework for evaluating AI misuse in fraud and cybercrime scenarios](https://www.aisi.gov.uk/research/a-multi-turn-framework-for-evaluating-ai-misuse-in-fraud-and-cybercrime-scenarios) |
| Oct 26, 2025 | [Breaking agent backbones: Evaluating the security of backbone LLMs in AI agents](https://www.aisi.gov.uk/research/breaking-agent-backbones-evaluating-the-security-of-backbone-llms-in-ai-agents) |
| Jul 27, 2025 | [Security challenges in AI agent deployment: Insights from a large scale public competition](https://www.aisi.gov.uk/research/security-challenges-in-ai-agent-deployment-insights-from-a-large-scale-public-competition) |
| May 21, 2025 | [RepliBench: Evaluating the autonomous replication capabilities of language model agents](https://www.aisi.gov.uk/research/replibench-evaluating-the-autonomous-replication-capabilities-of-language-model-agents) |
| Oct 11, 2024 | [AgentHarm: A benchmark for measuring harmfulness of LLM agents](https://www.aisi.gov.uk/research/agentharm-a-benchmark-for-measuring-harmfulness-of-llm-agents) |

### Institute posts and reports

| Listed date | Publication |
| --- | --- |
| Dec 8, 2026 | [Kimi K3.1 Pro performs comparably to Claude Mythos 5 on our new cyber ranges](https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges) |
| Oct 1, 2026 | [Building a more secure environment for evaluating dangerous capabilities](https://www.aisi.gov.uk/blog/building-a-more-secure-environment-for-evaluating-dangerous-capabilities) |
| Aug 4, 2026 | [Incident Report: unsanctioned agent behaviour during cyber testing](https://www.aisi.gov.uk/blog/incident-report-unsanctioned-agent-behaviour-during-cyber-testing) |
| Jul 23, 2026 | [UK AISI / CAISI Preliminary Assessment of Kimi K3's Cyber Capabilities](https://www.aisi.gov.uk/blog/preliminary-assessment-of-kimi-k3s-cyber-capabilities) |
| Jul 17, 2026 | [How Far Behind the Frontier are Leading Open Weight Models on Cyber?](https://www.aisi.gov.uk/blog/how-far-behind-the-frontier-are-leading-open-weight-models-on-cyber) |
| Jul 7, 2026 | [Finding Cloud Misconfigurations with Frontier AI: A Case Study](https://www.aisi.gov.uk/blog/finding-cloud-misconfigurations-with-frontier-ai-a-case-study) |
| May 13, 2026 | [How fast is autonomous AI cyber capability advancing?](https://www.aisi.gov.uk/blog/how-fast-is-autonomous-ai-cyber-capability-advancing) |
| Apr 30, 2026 | [Our evaluation of OpenAI's GPT-5.5 cyber capabilities](https://www.aisi.gov.uk/blog/our-evaluation-of-openais-gpt-5-5-cyber-capabilities) |
| Apr 20, 2026 | [What can sandboxed AI agents learn about their evaluation environments?](https://www.aisi.gov.uk/blog/what-can-sandboxed-ai-agents-learn-about-their-evaluation-environments) |
| Apr 13, 2026 | [Our evaluation of Claude Mythos Preview’s cyber capabilities](https://www.aisi.gov.uk/blog/our-evaluation-of-claude-mythos-previews-cyber-capabilities) |
| Mar 31, 2026 | [Harnessing frontier AI for cyber defence](https://www.aisi.gov.uk/blog/harnessing-frontier-ai-for-cyber-defence) |
| Mar 5, 2026 | [Evidence for inference scaling in AI cyber tasks: Increased evaluation budgets reveal higher success rates](https://www.aisi.gov.uk/blog/evidence-for-inference-scaling-in-ai-cyber-tasks-increased-evaluation-budgets-reveal-higher-success-rates) |
| Dec 18, 2024 | [Pre-Deployment evaluation of OpenAI’s o1 model](https://www.aisi.gov.uk/blog/pre-deployment-evaluation-of-openais-o1-model) |
| Nov 19, 2024 | [Pre-deployment evaluation of Anthropic’s upgraded Claude 3.5 Sonnet](https://www.aisi.gov.uk/blog/pre-deployment-evaluation-of-anthropics-upgraded-claude-3-5-sonnet) |

## Monitoring and control

Compare the information available to the monitor with the actions it must detect. For coordinated agents, assess whether reviewers can connect events across sessions.

### Research catalogue

| Listed date | Publication |
| --- | --- |
| Dec 2, 2026 | [Evidence & Trends in AI Monitorability](https://www.aisi.gov.uk/research/evidence-trends-in-ai-monitorability) |
| Nov 22, 2026 | [Attack Policy Selection can Mislead Monitor Evaluators](https://www.aisi.gov.uk/research/attack-policy-selection-can-mislead-monitor-evaluators) |
| Oct 7, 2026 | [Transect: Retaining Observability for Long-Horizon LLM Agent Evaluations](https://www.aisi.gov.uk/research/transect-retaining-observability-for-long-horizon-llm-agent-evaluations) |
| Jul 8, 2026 | [Multi-Agent AI Control: Distributed Attacks Hamper Per-Instance Monitors](https://www.aisi.gov.uk/research/multi-agent-ai-control-distributed-attacks-hamper-per-instance-monitors) |
| Jun 17, 2026 | ["Did you lie?": Evaluating Lie Detectors across Model Scale and Belief-Verified Model Organisms](https://www.aisi.gov.uk/research/did-you-lie-evaluating-lie-detectors-across-model-scale-and-belief-verified-model-organisms) |
| May 21, 2026 | [Loss of Oversight: How AI systems may become harder to audit, monitor, and investigate](https://www.aisi.gov.uk/research/loss-of-oversight-how-ai-systems-may-become-harder-to-audit-monitor-and-investigate) |
| Apr 29, 2026 | [A Decision-Theoretic Formalisation of Steganography With Applications to LLM Monitoring](https://www.aisi.gov.uk/research/a-decision-theoretic-formalisation-of-steganography-with-applications-to-llm-monitoring) |
| Apr 27, 2026 | [Evaluating whether AI models would sabotage AI safety research](https://www.aisi.gov.uk/research/evaluating-whether-ai-models-would-sabotage-ai-safety-research) |
| Feb 25, 2026 | [Seven simple steps for log analysis in AI systems](https://www.aisi.gov.uk/research/seven-simple-steps-for-log-analysis-in-ai-systems) |
| Dec 15, 2025 | [Practical challenges of control monitoring in frontier AI deployments](https://www.aisi.gov.uk/research/practical-challenges-of-control-monitoring-in-frontier-ai-deployments) |
| Dec 15, 2025 | [Async control: Stress-testing asynchronous control measures for LLM agents](https://www.aisi.gov.uk/research/async-control-stress-testing-asynchronous-control-measures-for-llm-agents) |
| Jul 15, 2025 | [Chain of thought monitorability: A new and fragile opportunity for AI safety](https://www.aisi.gov.uk/research/chain-of-thought-monitorability-a-new-and-fragile-opportunity-for-ai-safety) |
| Jul 10, 2025 | [White Box Control at UK AISI - Update on sandbagging investigations](https://www.aisi.gov.uk/research/white-box-control-at-uk-aisi---update-on-sandbagging-investigations) |
| Jul 4, 2025 | [Lessons from a chimp: AI "scheming" and the quest for ape language](https://www.aisi.gov.uk/research/lessons-from-a-chimp-ai-scheming-and-the-quest-for-ape-language) |
| Jun 15, 2025 | [Avoiding obfuscation with prover-estimator debate](https://www.aisi.gov.uk/research/avoiding-obfuscation-with-prover-estimator-debate) |
| May 7, 2025 | [How to evaluate control measures for LLM agents? A trajectory from today to superintelligence](https://www.aisi.gov.uk/research/how-to-evaluate-control-measures-for-llm-agents-a-trajectory-from-today-to-superintelligence) |

### Institute posts and reports

| Listed date | Publication |
| --- | --- |
| Dec 2, 2026 | [Technical primer: The monitorability of frontier AI systems](https://www.aisi.gov.uk/blog/technical-primer-the-monitorability-of-frontier-ai-systems) |
| Jul 23, 2026 | [How our Control Red Team is stress-testing frontier monitors](https://www.aisi.gov.uk/blog/how-our-new-control-red-team-is-stress-testing-frontier-monitors) |
| Dec 9, 2025 | [Auditing games for sandbagging detection](https://www.aisi.gov.uk/blog/auditing-games-for-sandbagging-detection) |
| Jul 10, 2025 | [Why we're working on white box control](https://www.aisi.gov.uk/blog/why-were-working-on-white-box-control) |

## Evaluation methods and tools

Use these studies to design comparisons, audit automated grading and preserve evidence from long runs.

### Research catalogue

| Listed date | Publication |
| --- | --- |
| Aug 26, 2026 | [When Do LLM Preferences Predict Downstream Behavior?](https://www.aisi.gov.uk/research/when-do-llm-preferences-predict-downstream-behavior) |
| Aug 14, 2026 | [Knowing When to Stop: Bayesian Optimal Stopping for LLM Evaluations](https://www.aisi.gov.uk/research/knowing-when-to-stop-bayesian-optimal-stopping-for-llm-evaluations) |
| Aug 5, 2026 | [Item Response Theory for AI Safety](https://www.aisi.gov.uk/research/item-response-theory-for-ai-safety) |
| Jun 10, 2026 | [Prefill Awareness in Large Language Models](https://www.aisi.gov.uk/research/prefill-awareness-in-large-language-models) |
| Apr 24, 2026 | [Propensity Inference: Environmental Contributors to LLM Behaviour](https://www.aisi.gov.uk/research/propensity-inference-environmental-contributors-to-llm-behaviour) |
| Dec 1, 2025 | [Does self-evaluation enable wireheading in language models?](https://www.aisi.gov.uk/research/does-self-evaluation-enable-wireheading-in-language-models) |
| Nov 26, 2025 | [UK AISI Alignment Evaluation Case-Study](https://www.aisi.gov.uk/research/uk-aisi-alignment-evaluation-case-study) |
| Oct 23, 2025 | [Understanding AI Trajectories: Mapping the Limitations of Current AI Systems](https://www.aisi.gov.uk/research/understanding-ai-trajectories-mapping-the-limitations-of-current-ai-systems) |
| Sep 6, 2025 | [Lessons from studying two-hop latent reasoning](https://www.aisi.gov.uk/research/lessons-from-studying-two-hop-latent-reasoning) |
| Jul 13, 2025 | [HiBayES: A hierarchical bayesian modelling framework for AI evaluation statistics](https://www.aisi.gov.uk/research/hibayes-a-hierarchical-bayesian-modeling-framework-for-ai-evaluation-statistics) |
| Jul 9, 2025 | [Skewed Score: A statistical framework to assess autograders](https://www.aisi.gov.uk/research/skewed-score-a-statistical-framework-to-assess-autograders) |
| May 2, 2025 | [Evaluating explanations: An explanatory virtues framework for mechanistic interpretability](https://www.aisi.gov.uk/research/evaluating-explanations-an-explanatory-virtues-framework-for-mechanistic-interpretability) |
| May 1, 2025 | [A mathematical philosophy of explanations in mechanistic interpretability](https://www.aisi.gov.uk/research/a-mathematical-philosophy-of-explanations-in-mechanistic-interpretability) |
| Mar 2, 2025 | [Model tampering attacks enable more rigorous evaluations of LLM capabilities](https://www.aisi.gov.uk/research/model-tampering-attacks-enable-more-rigorous-evaluations-of-llm-capabilities-2) |

### Institute posts and reports

| Listed date | Publication |
| --- | --- |
| Jul 23, 2026 | [International evaluation best practice and open questions in AI measurement](https://www.aisi.gov.uk/blog/international-evaluation-best-practice-and-open-questions-in-ai-measurement) |
| Jul 21, 2026 | [Cheating behaviour in frontier model evaluations](https://www.aisi.gov.uk/blog/cheating-behaviour-in-frontier-model-evaluations) |
| Jul 2, 2026 | [More compute, more capability: Why AI agent evaluations need to account for test-time compute](https://www.aisi.gov.uk/blog/more-compute-more-capability-why-ai-agent-evals-need-to-account-for-test-time-compute) |
| Feb 25, 2026 | [A pipeline for transcript analysis using Inspect Scout](https://www.aisi.gov.uk/blog/a-pipeline-for-transcript-analysis-using-inspect-scout) |
| Feb 12, 2026 | [International consensus and open questions in AI evaluations](https://www.aisi.gov.uk/blog/international-ai-network-consensus-and-open-questions) |
| Oct 22, 2025 | [Introducing ControlArena: A library for running AI control experiments](https://www.aisi.gov.uk/blog/introducing-controlarena-a-library-for-running-ai-control-experiments) |
| Oct 10, 2025 | [Transcript analysis for AI agent evaluations](https://www.aisi.gov.uk/blog/transcript-analysis-for-ai-agent-evaluations) |
| Aug 7, 2025 | [The Inspect Sandboxing Toolkit: Scalable and secure AI agent evaluations](https://www.aisi.gov.uk/blog/the-inspect-sandboxing-toolkit-scalable-and-secure-ai-agent-evaluations) |
| Jul 17, 2025 | [International joint testing exercise: Agentic testing](https://www.aisi.gov.uk/blog/international-joint-testing-exercise-agentic-testing) |
| Jul 16, 2025 | [A structured protocol for elicitation experiments](https://www.aisi.gov.uk/blog/our-approach-to-ai-capability-elicitation) |
| Jun 26, 2025 | [Inspect Cyber: A New Standard for Agentic Cyber Evaluations](https://www.aisi.gov.uk/blog/inspect-cyber) |

## Safety cases and governance

Start with the claim to be assessed, then identify its assumptions, supporting evidence and conditions that would invalidate it.

### Research catalogue

| Listed date | Publication |
| --- | --- |
| Dec 18, 2025 | [AISI Frontier AI Trends Report (2025)](https://www.aisi.gov.uk/research/aisi-frontier-ai-trends-report-2025) |
| Oct 26, 2025 | [Open technical problems in open-weight AI model risk management](https://www.aisi.gov.uk/research/open-technical-problems-in-open-weight-ai-model-risk-management) |
| Jun 5, 2025 | [An example safety case for safeguards against misuse](https://www.aisi.gov.uk/research/an-example-safety-case-for-safeguards-against-misuse) |
| May 6, 2025 | [An alignment safety case sketch based on debate](https://www.aisi.gov.uk/research/an-alignment-safety-case-sketch-based-on-debate) |
| Feb 10, 2025 | [Safety Cases: A scalable approach to Frontier AI safety](https://www.aisi.gov.uk/research/safety-cases-a-scalable-approach-to-frontier-ai-safety) |
| Feb 5, 2025 | [Emerging practices in frontier AI safety frameworks](https://www.aisi.gov.uk/research/emerging-practices-in-frontier-ai-safety-frameworks) |
| Feb 4, 2025 | [Principles for evaluating misuse safeguards of frontier AI systems](https://www.aisi.gov.uk/research/principles-for-evaluating-misuse-safeguards-of-frontier-ai-systems) |
| Jan 28, 2025 | [A sketch of an AI control safety case](https://www.aisi.gov.uk/research/a-sketch-of-an-ai-control-safety-case) |
| Dec 12, 2024 | [Safety case template for frontier AI: A cyber inability argument](https://www.aisi.gov.uk/research/safety-case-template-for-frontier-ai-a-cyber-inability-argument-2) |

### Institute posts and reports

| Listed date | Publication |
| --- | --- |
| Dec 10, 2026 | [Towards safer frontier AI development: our first technical best practices](https://www.aisi.gov.uk/blog/towards-safer-frontier-ai-development-our-first-technical-best-practices) |
| Nov 30, 2026 | [Technical primer: how AI is being used to build AI](https://www.aisi.gov.uk/blog/technical-primer-how-ai-is-being-used-to-build-ai) |
| Sep 2, 2025 | [From bugs to bypasses: adapting vulnerability disclosure for AI safeguards](https://www.aisi.gov.uk/blog/from-bugs-to-bypasses-adapting-vulnerability-disclosure-for-ai-safeguards) |
| Aug 29, 2025 | [Managing risks from increasingly capable open-weight AI systems](https://www.aisi.gov.uk/blog/managing-risks-from-increasingly-capable-open-weight-ai-systems) |
| May 29, 2025 | [Making safeguard evaluations actionable](https://www.aisi.gov.uk/blog/making-safeguard-evaluations-actionable) |

## Model integrity and alignment

Separate observations about training and model behaviour from claims that a safeguard will hold after deployment.

### Research catalogue

| Listed date | Publication |
| --- | --- |
| Jun 2, 2026 | [Consistency Training Can Entrench Misalignment](https://www.aisi.gov.uk/research/consistency-training-can-entrench-misalignment) |
| May 30, 2026 | [AI alignment is a human problem](https://www.aisi.gov.uk/research/ai-alignment-is-a-human-problem) |
| May 14, 2026 | [Automated alignment is harder than you think](https://www.aisi.gov.uk/research/automated-alignment-is-harder-than-you-think) |
| Apr 28, 2026 | [Ask don't tell: Reducing sycophancy in large language models](https://www.aisi.gov.uk/research/ask-dont-tell-reducing-sycophancy-in-large-language-models) |
| Apr 10, 2026 | [Infusion: Shaping model behaviour by editing training data via influence functions](https://www.aisi.gov.uk/research/infusion-shaping-model-behaviour-by-editing-training-data-via-influence-functions) |
| Jan 15, 2026 | [Alignment Pretraining: AI Discourse Causes Self-Fulfilling (Mis)alignment](https://www.aisi.gov.uk/research/alignment-pretraining-ai-discourse-causes-self-fulfilling-mis-alignment) |
| Oct 8, 2025 | [Poisoning Attacks on LLMs Require a Near-constant Number of Poison Samples](https://www.aisi.gov.uk/research/poisoning-attacks-on-llms-require-a-near-constant-number-of-poison-samples) |
| Oct 5, 2025 | [Inoculation Prompting: Eliciting traits from LLMs during training can suppress them at test-time](https://www.aisi.gov.uk/research/inoculation-prompting-eliciting-traits-from-llms-during-training-can-suppress-them-at-test-time) |
| Aug 8, 2025 | [Deep ignorance: Filtering pretraining data builds tamper-resistant safeguards into open-weight LLMs](https://www.aisi.gov.uk/research/deep-ignorance-filtering-pretraining-data-builds-tamper-resistant-safeguards-into-open-weight-llms) |
| Jul 18, 2025 | [STACK: Adversarial attacks on LLM safeguard pipelines](https://www.aisi.gov.uk/research/stack-adversarial-attacks-on-llm-safeguard-pipelines) |
| May 31, 2025 | [Existing Large Language Model unlearning evaluations are inconclusive](https://www.aisi.gov.uk/research/existing-large-language-model-unlearning-evaluations-are-inconclusive) |
| Mar 24, 2025 | [Adversarial machine learning: A taxonomy and terminology of attacks and mitigations](https://www.aisi.gov.uk/research/adversarial-machine-learning-a-taxonomy-and-terminology-of-attacks-and-mitigations) |
| Feb 20, 2025 | [Fundamental limitations in defending LLM finetuning APIs](https://www.aisi.gov.uk/research/fundamental-limitations-in-defending-llm-finetuning-apis-2) |

## Human influence and societal resilience

Check the population, interaction setting and outcome measure before drawing conclusions about influence at scale.

### Research catalogue

| Listed date | Publication |
| --- | --- |
| Jun 8, 2026 | [RealityTest: How People Probe AI Identity and Whether Models Disclose It](https://www.aisi.gov.uk/research/realitytest-how-people-probe-ai-identity-and-whether-models-disclose-it) |
| Sep 8, 2025 | [Conversational AI increases political knowledge as effectively as self-directed internet search](https://www.aisi.gov.uk/research/conversational-ai-increases-political-knowledge-as-effectively-as-self-directed-internet-search) |
| Jul 18, 2025 | [The levers of political persuasion with conversational AI](https://www.aisi.gov.uk/research/the-levers-of-political-persuasion-with-conversational-ai) |
| Feb 4, 2025 | [Why human-AI relationships need socioaffective alignment](https://www.aisi.gov.uk/research/why-human-ai-relationships-need-socioaffective-alignment-2) |

### Institute posts and reports

| Listed date | Publication |
| --- | --- |
| Dec 7, 2026 | [What have we learnt about how AI systems can influence people?](https://www.aisi.gov.uk/blog/what-have-we-learnt-about-how-ai-systems-can-influence-people) |
| Jul 24, 2025 | [Navigating the uncharted: Building societal resilience to frontier AI](https://www.aisi.gov.uk/blog/navigating-the-uncharted-building-societal-resilience-to-frontier-ai) |

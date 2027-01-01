# AI Strategic Foresight and National Resilience

Curated primary-source catalog for strategic foresight, anticipatory governance, AI capability trajectories, emerging critical risks and national resilience. Entries are bibliographic annotations, not new frameworks, predictions, standards or endorsements. Links point to the publishers; no third-party full texts are reproduced.

[Explore 14 foresight methods through a hospital cybersecurity case](#cyber-foresight-methods)

## Interactive knowledge hub

[Open the interactive Strategic Foresight portal](https://yuval14.github.io/Artificial-Intelligence-Cyber-Shield/AI-Strategic-Foresight/) (GitHub Pages, when enabled) | [Structured catalog](data/catalog.json)

The portal offers searchable resources and citation export, a glossary and methodology explorer, provisional coverage tags, qualitative scenario comparison, user-defined policy stress testing with evidence records, and a manual horizon scanning register. User assessments are not published evidence; export them before leaving the page. No live monitoring is provided.

## Key concepts: Forecasting vs. Foresight

The definitions below are paraphrased from established methodological sources; they are not original definitions or verbatim quotations.

**Forecasting:** Estimating future outcomes from available evidence, including historical observations, statistical models and relevant knowledge about future events. Forecasts may express expected values, probabilities or uncertainty ranges (Hyndman & Athanasopoulos, 2018; OECD, 2026).

**Strategic foresight:** A systematic exploration of alternative plausible futures and their implications for present decisions. It addresses uncertainty, discontinuities and nonlinear change rather than seeking to predict one outcome (European Commission, n.d.; OECD, n.d., 2025, 2026). Foresight can also examine low-plausibility disruptions when relevant to preparedness.

| Dimension | Forecasting | Strategic foresight |
| --- | --- | --- |
| Core question | What is likely to happen? | What could happen, and how should we prepare? |
| Evidence | Historical observations, current evidence and explicit assumptions | Trends, emerging signals, drivers and critical uncertainties |
| Methods | Statistical estimation, time series and expert judgment | Horizon scanning, scenario planning, stress testing and backcasting |
| Outputs | Estimates, predictions and uncertainty intervals where appropriate | Alternative futures, implications, robust actions and contingencies |
| Illustrative cyber example | Estimate ransomware incident volumes next year | Explore how autonomous offensive AI might reshape national cyber defense by 2035 |

**Planning horizons (editorial guidance):** Short-to-medium-term forecasting may use horizons of up to approximately three years; medium-to-long-term foresight may use five to ten years or longer. These are suggested planning windows for this repository, not universal definitions or limits established by the cited sources. The appropriate horizon depends on the question, evidence and decision cycle. Forecasting can support long-term decisions, and foresight can address near-term uncertainty.

The approaches are complementary: forecasts can inform scenario assumptions, while foresight can test their robustness. Do not treat scenario narratives as probabilistic forecasts without a defensible estimation method (OECD, 2025, 2026).

### Conceptual illustration

![Forecasting vs. Strategic Foresight - conceptual comparison](forecasting-vs-foresight-conceptual.svg)

*Conceptual illustration: forecasting focuses on estimating expected outcomes, whereas foresight explores a space of alternative futures. This diagram does not represent quantitative data. The planning horizons are illustrative, not fixed methodological limits.*

### Related terminology

| Term | Working definition (paraphrased) | Source |
| --- | --- | --- |
| Futures thinking | Broad orientation toward alternative future possibilities | OECD (2026) |
| Horizon scanning | Systematic collection of early evidence of emerging change | Government Office for Science (2024) |
| Weak signals | Preliminary indications whose eventual significance remains unclear | OECD (2026) |
| Scenario planning | Construction of contrasting future narratives to examine implications | OECD (n.d.) |
| Anticipatory governance | Institutional capacity to prepare for and adapt to change | OECD (2026) |
| Policy stress testing (windtunnelling) | Testing strategic options under contrasting external conditions | Government Office for Science (2024) |
| Backcasting | Working backward from a desired future to identify required actions | Government Office for Science (2024) |
| Roadmapping | Sequencing milestones and inputs toward a strategic objective | Government Office for Science (2024) |

### Terminology references

European Commission. (n.d.). *Strategic foresight*. Retrieved December 3, 2026, from https://commission.europa.eu/strategy-and-policy/strategic-foresight_en

Government Office for Science. (2024). *The Futures Toolkit*. GOV.UK. https://www.gov.uk/government/publications/futures-toolkit-for-policy-makers-and-analysts/the-futures-toolkit-html

Hyndman, R. J., & Athanasopoulos, G. (2018). *Forecasting: Principles and practice* (2nd ed.). OTexts. https://otexts.robjhyndman.com/fpp2/intro.html

OECD. (n.d.). *Strategic foresight*. Retrieved December 3, 2026, from https://www.oecd.org/en/about/programmes/strategic-foresight.html

OECD. (2025). *Strategic foresight toolkit for resilient public policy: A comprehensive foresight methodology to support sustainable and future-ready public policy*. https://doi.org/10.1787/bcdd9304-en

OECD. (2026). *Strategic foresight for future-fit education policy: International experiences and lessons learned* (Annex B, Glossary of strategic foresight terms). https://www.oecd.org/en/publications/strategic-foresight-for-future-fit-education-policy_9b622903-en/full-report/glossary-of-strategic-foresight-terms_823a8a0c.html

## Cyber foresight methods

**Decision for 2035.** Should a hospital network invest in a shared backup identity service, independent local access or both? The examples below use one fictional case. The deadlines and service targets illustrate decisions a team could test. They carry no clinical or regulatory authority. The references support the methods. The cyber applications are editorial examples.

| Question | Methods to consider |
| --- | --- |
| What is changing and whose perspective is missing? | Horizon scanning, STEEPV, Delphi |
| Which uncertainties could change our decision? | Driver mapping, Wilson Matrix |
| Which dependencies might amplify disruption? | Cross-impact analysis, Vester influence matrix, MICMAC |
| Which futures and indirect effects should we explore? | 2x2 scenario matrix, morphological analysis, futures wheel |
| What should we fund now and how could we test it? | Three Horizons, policy stress testing, backcasting |

### Detect and prioritise change

#### Horizon scanning

Collect dated observations from diverse sources. Group related signals, check for a common origin and record what would strengthen or weaken each interpretation. [Government Office for Science (2024)](https://www.gov.uk/government/publications/futures-toolkit-for-policy-makers-and-analysts/the-futures-toolkit-html)

**Cyber example.** Three hospital tenders require offline access. Check whether they copied one template before treating them as independent evidence of a change in demand.

**Output.** Signal register.

#### STEEPV

Sort drivers into societal, technological, economic, environmental, political and values categories. Use empty categories to identify missing perspectives. [Government Office for Science (2024)](https://www.gov.uk/government/publications/futures-toolkit-for-policy-makers-and-analysts/the-futures-toolkit-html)

**Cyber example.** For emergency access, examine staff turnover, offline credentials, licensing costs, power disruption, sovereignty rules and patient privacy, respectively.

**Output.** Driver inventory.

#### Delphi method

Collect independent judgments in successive rounds. Share anonymised summaries and reasons, invite revisions and preserve persistent disagreement. [Dalkey & Helmer (1963)](https://doi.org/10.1287/mnsc.9.3.458)

**Cyber example.** Ask hospital operators how long they could sustain offline access. Separate estimates for staffed and unstaffed shifts if the panel identifies staffing as the reason for disagreement.

**Output.** Expert estimates and dissent.

#### Driver mapping

Cluster observations into forces that could change a decision. Specify the direction, time horizon and evidence for each force before comparing importance and uncertainty. [Government Office for Science (2024)](https://www.gov.uk/government/publications/futures-toolkit-for-policy-makers-and-analysts/the-futures-toolkit-html)

**Cyber example.** Group shared login contracts and supplier consolidation under identity provider concentration. Keep local recovery capability separate because hospitals can change it independently.

**Output.** Map of drivers and assumptions.

#### Wilson Matrix

Place each driver on two axes, its impact on the decision and uncertainty about its future course. Use high-impact, uncertain drivers to distinguish scenarios. [Amer et al. (2013)](https://doi.org/10.1016/j.futures.2012.10.003)

**Cyber example.** Treat continuing demand for emergency care as a planning assumption. Explore alternative futures for provider concentration because its direction could change the value of a shared fallback.

**Output.** Critical uncertainties.

Driver mapping can incorporate the Wilson Matrix directly. A team that has already assessed impact and uncertainty can reuse that assessment. Uncertainty concerns how confidently we can describe a future development. A likelihood estimate concerns the chance of a specified event within a defined period.

| Impact on the decision | Lower uncertainty | Higher uncertainty |
| --- | --- | --- |
| Higher | Include in the baseline and review assumptions | Build scenarios around alternative outcomes |
| Lower | Revisit at the next planning cycle | Monitor for signals that could raise impact |

The two axes above classify drivers. The scenario matrix below uses two selected drivers as its axes. Each cell then describes a possible operating environment.

### Examine dependencies

#### Cross-impact analysis

For each ordered pair of events, compare the assessed likelihood of the second event with and without the first. Record the mechanism and time window. Keep qualitative judgments qualitative. [Gordon & Hayward (1968)](https://doi.org/10.1016/S0016-3287(68)80003-5)

**Cyber example.** Would a regional identity outage increase the chance of help-desk overload within an hour? Compare hospitals with local sign-in against those requiring central support.

**Output.** Conditional event matrix.

#### Vester influence matrix

Score the strength of each direct influence from row to column. Compare outgoing row totals (active sums) and incoming column totals (passive sums) to identify potential leverage points and sensitive outcomes. [Priester et al. (2014)](https://doi.org/10.1016/j.trpro.2014.11.008)

**Cyber example.** Score how staffing, reset queues and access delays affect one another. A high incoming total for delays suggests tracking them as an outcome. Test staffing changes in an exercise.

**Output.** Direct influence profiles.

#### MICMAC

Map direct influence and dependence, then use successive matrix powers to examine indirect paths. Compare rankings and test whether small changes in judgments alter the result. [Godet et al. (2009)](https://archivo.cepal.org/pdfs/GuiaProspectiva/Godet-strategic-foresight-n10-2009.pdf)

**Cyber example.** Trace how contract terms affect offline testing, which affects recovery readiness. Check whether procurement becomes more influential when indirect paths count.

**Output.** Direct and indirect rankings.

### Develop scenarios and trace consequences

#### 2x2 scenario matrix

Choose two important uncertainties that can vary independently. Define plausible endpoints and describe the four combinations, checking each for internal consistency. [Government Office for Science (2024)](https://www.gov.uk/government/publications/futures-toolkit-for-policy-makers-and-analysts/the-futures-toolkit-html)

**Cyber example.** Cross concentrated or distributed identity provision with strong or weak local recovery. In the concentrated but well-prepared case, test whether local access survives a common outage.

**Output.** Four contrasting scenarios.

| Identity provision | Strong local recovery | Weak local recovery |
| --- | --- | --- |
| Concentrated | Sites switch locally during a shared outage. Test how long they can operate. | Many sites lose access together. Test regional support capacity. |
| Distributed | Sites recover separately. Test reconciliation across providers. | Disruption may remain local. Test how affected sites obtain mutual assistance. |

#### Morphological analysis

List possible states for several dimensions. Check pairs for incompatibility, then review whole combinations for plausibility and select distinct cases. [Government Office for Science (2024)](https://www.gov.uk/government/publications/futures-toolkit-for-policy-makers-and-analysts/the-futures-toolkit-html)

**Cyber example.** Combine connectivity, credential availability and staffing. Exclude a remote-only approval process during total isolation unless an independent communication channel exists.

**Output.** Consistent scenario combinations.

#### Futures wheel

Start with one change and branch out to immediate consequences, then effects of those consequences. Label assumptions on each branch. [Government Office for Science (2024)](https://www.gov.uk/government/publications/futures-toolkit-for-policy-makers-and-analysts/the-futures-toolkit-html)

**Cyber example.** Loss of central sign-in leads to paper orders, then a reconciliation backlog, then delayed transfers. Ask clinical teams where safeguards could interrupt that sequence.

**Output.** Map of cascading effects.

### Test options and plan the transition

#### Three Horizons

Compare the dominant current pattern, emerging alternatives and transitional innovations. Examine how all three coexist and which experiments could prolong dependence on the current system. [Sharpe et al. (2016)](https://doi.org/10.5751/ES-08388-210247)

**Cyber example.** Compare central login today, pilots of local access and a future with independently recoverable sites. Check whether a pilot still needs the central service to start.

**Output.** Transition choices.

#### Policy stress testing (Wind Tunnelling)

Compare the same policy across scenarios using common criteria. Record where it fails, what adaptation would help and what signal would trigger a review. [Government Office for Science (2024)](https://www.gov.uk/government/publications/futures-toolkit-for-policy-makers-and-analysts/the-futures-toolkit-html)

**Cyber example.** Test a regional backup login service in all four scenarios. If both login paths rely on one provider, require a separate recovery path before accepting the design.

**Output.** Policy comparison and triggers.

#### Backcasting

Define a measurable future outcome. Work backwards through its prerequisites, assigning owners and evidence to the earliest decisions. [Government Office for Science (2024)](https://www.gov.uk/government/publications/futures-toolkit-for-policy-makers-and-analysts/the-futures-toolkit-html)

**Cyber example.** For a 2035 goal of four hours of independent emergency access, require a multi-site drill by 2033, site pilots by 2030 and procurement criteria in the next contract cycle.

**Output.** Dated prerequisites.

### Method references

Amer, M., Daim, T. U., & Jetter, A. (2013). A review of scenario planning. *Futures, 46*, 23-40. <https://doi.org/10.1016/j.futures.2012.10.003>

Dalkey, N., & Helmer, O. (1963). An experimental application of the DELPHI method to the use of experts. *Management Science, 9*(3), 458-467. <https://doi.org/10.1287/mnsc.9.3.458>

Godet, M., Durance, P., & Gerber, A. (2009). *Strategic foresight: La prospective. Use and misuse of scenario building* (LIPSOR Working Paper No. 10). Conservatoire national des arts et métiers. <https://archivo.cepal.org/pdfs/GuiaProspectiva/Godet-strategic-foresight-n10-2009.pdf>

Gordon, T. J., & Hayward, H. (1968). Initial experiments with the cross impact matrix method of forecasting. *Futures, 1*(2), 100-116. <https://doi.org/10.1016/S0016-3287(68)80003-5>

Government Office for Science. (2024). *The futures toolkit*. GOV.UK. <https://www.gov.uk/government/publications/futures-toolkit-for-policy-makers-and-analysts/the-futures-toolkit-html>

Priester, R., Miramontes, M., & Wulfhorst, G. (2014). A generic code of urban mobility: How can cities drive future sustainable development? *Transportation Research Procedia, 4*, 90-102. <https://doi.org/10.1016/j.trpro.2014.11.008>

Sharpe, B., Hodgson, A., Leicester, G., Lyon, A., & Fazey, I. (2016). Three horizons: A pathways practice for transformation. *Ecology and Society, 21*(2), Article 47. <https://doi.org/10.5751/ES-08388-210247>

## Institutionalising Strategic Foresight for National Resilience

**Primary source:** European Commission, Joint Research Centre (JRC), *From mindset to action: A handbook for future-oriented policymaking* (2026, JRC147831; [official DOI](https://doi.org/10.2760/9966708)). This is a public-sector policymaking handbook, **not** an AI-specific risk assessment or a cybersecurity standard. Its governance methods are potentially transferable to national AI, cyber and emerging-technology strategy, but those adaptations are editorial proposals rather than findings of the handbook.

### From foresight exercises to sustained decision-making

The JRC handbook distinguishes the use of foresight methods in individual policy decisions from the **institutionalisation** of future-oriented policymaking: embedding longer-term questions into recurring policymaking procedures, budgets, evaluation, professional capacity and public accountability. It emphasises context-sensitive, iterative implementation rather than a universal organisational model or a one-off foresight report (Introduction, pp. 9-17; Chapters 3-4, pp. 75-147).

The handbook presents **five complementary roles**, not necessarily five separate job positions:

| Handbook role | Institutional contribution | Illustrative national cyber / AI adaptation (editorial) |
| --- | --- | --- |
| Policymaker | Brings future-oriented evidence into ordinary policy choices and impact assessments | Require explicit alternative futures and assumptions in cyber/AI policy briefs |
| Architect | Connects foresight to mandates, structures, decision rules, reporting and scrutiny | Establish a responsible coordinating function and integrate scenario tests into national strategy and budget review |
| Capacity builder | Embeds competencies in training, communities of practice and leadership development | Train regulators, incident planners, procurement professionals and senior leaders to use foresight methods |
| Connector | Builds ongoing ties across institutions, sectors and civil society | Create recurring government-industry-academia-civil-society foresight forums |
| Changemaker | Builds public legitimacy and cross-party support for long-term decisions | Communicate trade-offs, intergenerational consequences and continuity requirements |

These roles are described in the handbook (pp. 15-21), with detailed actions in Chapters 2-4.

### Implementation pathway - three handbook maps

1. **Map 1 - Enhance policymaking (pp. 70-74):** Define a live decision, why the long term matters, the policy-cycle stage, appropriate foresight tools, participants and observable success criteria.
2. **Map 2 - Institutionalise within a unit or organisation (pp. 94-101):** Compare present and desired structures, incentives, capabilities and culture; identify gaps, a transition plan and accountability.
3. **Map 3 - Build the broader ecosystem (pp. 131-147):** Map the current stakeholder network, a desired future network and concrete transition actions, including who is responsible for maintaining links and tracking outcomes.

For a national cyber or AI programme, begin with one policy question (for example, resilience of critical services under different autonomy trajectories), then formalise its assumptions review, link the findings to budget and procurement decisions, and expand into cross-sector coordination. This is an **illustrative application**, not a prescribed JRC sequence for cybersecurity.

### Transferable foresight practices

The handbook groups **15 foresight tools** in its overview table (p. 36), including horizon scanning, megatrends, assumption testing, systems mapping, futures wheels, scenario building, three horizons, backcasting, wind-tunnelling and future checks. It also identifies **seven policymaking actions** (pp. 30-34): understand change; anticipate crises; co-create visions; strengthen evidence; analyse trade-offs; set priorities and align resources; and tackle complex issues.

For AI and cyber policy, possible applications include monitoring weak signals in autonomous capability development, stress-testing dependencies under alternative technology futures, tracking second- and third-order disruptions, and assessing cross-border and intergenerational impacts. Evidence of what might happen must remain separate from probability estimates and policy preferences.

### Proposed institutional maturity review (editorial - not a JRC score)

Use the following **qualitative review questions** as an optional local diagnostic. The JRC handbook does **not** publish this five-dimension maturity model, numerical maturity levels or validated cybersecurity benchmarks.

| Proposed assessment dimension | Review question | Potential evidence |
| --- | --- | --- |
| Decision integration | Do alternative futures and explicit assumptions influence actual decisions? | Decision briefs, impact assessments, documented changes |
| Organisational anchoring | Are ownership, mandates and recurring review cycles clear? | Terms of reference, reporting schedules, governance records |
| Skills and continuity | Can staff and leaders repeat the methods despite turnover? | Training records, guidance, communities of practice |
| Ecosystem connections | Are government, academia, industry and civil society linked to decisions? | Recurring forums, documented responses to external input |
| Adaptive accountability | Are signals, budgets, outcomes and scenario assumptions periodically reconsidered? | Indicators, reassessment triggers, revisions and audits |

**Interpretation:** Report each dimension as *not evidenced*, *partially evidenced* or *routinely evidenced*, with documentary justification; these are proposed descriptive labels, not an official JRC scale. Avoid aggregating them into a numeric national ranking without empirical validation.

### Boundary conditions and evidence quality

The JRC report is an evidence-informed practical handbook drawing on comparative mapping, desk research, stakeholder input and case studies. It does not establish experimentally validated effect sizes for institutional reforms. Do not claim that adopting any single role or foresight tool guarantees national resilience or reduces cyber losses. Its national examples illustrate viable institutional arrangements, not controlled causal comparisons.

**APA reference:** Bol, E., Trainauskiene, S., Fernández, F., Bosch, F., Glenday, P., Seary, K., Rodriguez, L., & Astudillo, C. (2026). *From mindset to action: A handbook for future-oriented policymaking*. Publications Office of the European Union. https://doi.org/10.2760/9966708

## Systems and Innovation Research - Historical Foundations of Strategic Foresight

**Primary sources:** [Systems and Innovation Research in Transition](https://doi.org/10.1007/978-3-031-66100-6) (Edler & Walz, 2024) and its dedicated chapter, [Foresight: Fifty Years to Think Your Futures](https://doi.org/10.1007/978-3-031-66100-6_4) (Cuhls et al., 2024, pp. 73-106). The open-access Springer volume examines five decades of systems and innovation research, drawing particularly on European and German experience. It is not an AI-specific cybersecurity framework.

### Findings from the source

- **From forecasting to foresight:** The field evolved from seeking a predetermined future to examining alternative plausible, probable and desirable futures, acknowledging uncertainty and complexity.
- **Institutionalisation and participation:** Foresight increasingly connects diverse actors in innovation systems and is embedded in policy and organisational strategy.
- **Horizon scanning and machine-based analysis:** Big data, natural language processing and quantitative modelling can extend signal detection and scenario development, but impressive computational capabilities may create false certainty. Human interpretation and scrutiny of underlying assumptions remain necessary (Cuhls et al., 2024, pp. 94-95).
- **Mission-oriented innovation:** Policy can help direct innovation towards societal challenges. Foresight must balance predefined objectives with openness to unexpected futures; resilience includes adaptation and transformation, rather than recovery alone (Cuhls et al., 2024, p. 92).
- **Proactive policy and technology assessment:** The volume discusses anticipatory intervention, technology sovereignty and systemic resilience (Lindner et al., 2024, pp. 28-30), and the Collingridge dilemma: early in a technology lifecycle, influence is relatively feasible but consequences are uncertain; later, knowledge improves but changing established systems is harder (Heyen et al., 2024, p. 163).

### Illustrative implications for AI and national cyber resilience (editorial)

| Concept | Defensive policy application |
| --- | --- |
| Horizon scanning | Monitor weak signals in AI capabilities, agent autonomy, security evaluation, cryptanalysis and critical supply chains; retain provenance and confidence judgments. |
| Alternative futures | Stress-test national cyber policies across different capability, adoption and dependency trajectories instead of relying on a single forecast. |
| Technology assessment and the Collingridge dilemma | Evaluate emerging AI and cryptographic technologies before large-scale procurement; retain changeability and review gates as adoption grows. |
| Technology sovereignty and resilience | Map cross-sector dependencies, concentration and recovery alternatives; assess systemic and cascading failure scenarios. |
| Mission-oriented innovation | Connect research priorities, procurement, standards and measurable defensive outcomes to national resilience objectives. |
| Adaptive governance | Establish recurring assumption reviews, evidence thresholds and policy reassessment triggers. |

An illustrative cycle is: horizon scanning -> strategic intelligence and alternative futures -> technology and systemic risk assessment -> national mission and policy design -> implementation and continuous measurement -> reassessment. This is an editorial adaptation, not a framework or a validated outcome claimed by the authors.

**Evidence boundary:** The book is a historical research anthology, not a systematic global review or an empirical validation of these cyber applications. The supplied PDF was checked for the introduction and relevant chapters; it ends at printed page 290 and does not include the concluding chapter listed in the contents. The open-access source is licensed CC BY 4.0 unless otherwise indicated; this repository provides citations and original annotations, not a reproduction of the publication.

**References**

- Edler, J., & Walz, R. (Eds.). (2024). *Systems and innovation research in transition: Research questions and trends in historical perspective*. Springer. https://doi.org/10.1007/978-3-031-66100-6
- Cuhls, K., Dönitz, E., Erdmann, L., Gransche, B., Kimpeler, S., Schirrmeister, E., & Warnke, P. (2024). Foresight: Fifty years to think your futures. In J. Edler & R. Walz (Eds.), *Systems and innovation research in transition: Research questions and trends in historical perspective* (pp. 73-106). Springer. https://doi.org/10.1007/978-3-031-66100-6_4
- Lindner, R., Edler, J., & Daimer, S. (2024). Understanding paradigm change in science, technology, and innovation policy: Between science push and policy pull. In J. Edler & R. Walz (Eds.), *Systems and innovation research in transition: Research questions and trends in historical perspective* (pp. 7-38). Springer. https://doi.org/10.1007/978-3-031-66100-6_2
- Heyen, N. B., Friedewald, M., Jochem, E., Reiß, T., & Thielmann, A. (2024). Assessing technological innovations: From early warning to the governance of socio-technical transformations. In J. Edler & R. Walz (Eds.), *Systems and innovation research in transition: Research questions and trends in historical perspective* (pp. 145-172). Springer. https://doi.org/10.1007/978-3-031-66100-6_6

## AI scenarios and capability trajectories

1. Government Office for Science. (2026, June 15). *AI scenarios 2030: Helping policymakers plan for the future of AI*. [GOV.UK](https://www.gov.uk/government/publications/ai-scenarios-2030-helping-policymakers-plan-for-the-future-of-ai/ai-scenarios-2030-helping-policymakers-plan-for-the-future-of-ai). Government foresight report; five scenarios across three capability trajectories, with security, geopolitical, economic and social implications.
2. Hobbs, H., Docherty, D., Aranda, L., Perset, K., Sugimoto, K., & Kierzenkowski, R. (2026). *Exploring possible AI trajectories through 2030* (OECD Artificial Intelligence Papers No. 55). OECD Publishing. https://doi.org/10.1787/cb41117a-en. Working paper; four alternative trajectories for AI progress.
3. International AI Safety Report. (2026, February 3). *International AI Safety Report 2026*. [Official report](https://internationalaisafetyreport.org/publication/international-ai-safety-report-2026). Scientific evidence review of general-purpose AI capabilities and risks; distinct from scenario exercises.

## Foresight methods and practical exercises

**Institutionalisation companion:** The 2026 JRC handbook is discussed in [Institutionalising Strategic Foresight for National Resilience](#institutionalising-strategic-foresight-for-national-resilience). It complements rather than replaces the tools below.

4. Government Office for Science. (2024). *Futures toolkit for policymakers and analysts*. [GOV.UK](https://www.gov.uk/government/publications/futures-toolkit-for-policy-makers-and-analysts). Twelve futures tools, implementation guidance and pathways for policy development.
5. Government Office for Science. (2026, September 22). *Futures Toolkit: Resources for government officials* [Updated collection]. [GOV.UK](https://www.gov.uk/government/collections/futures-toolkit-resources-for-government-officials). Facilitator guides and worksheets for horizon scanning, driver mapping, scenarios, windtunnelling, backcasting and roadmapping.
6. OECD. (2025). *Strategic foresight toolkit for resilient public policy: A comprehensive foresight methodology to support sustainable and future-ready public policy*. OECD Publishing. https://doi.org/10.1787/bcdd9304-en. Five-step process and 25 hypothetical disruptions across 2030-2050; includes facilitation guidance.

## Emerging risks and anticipatory governance

7. OECD. (2024). *Assessing potential future artificial intelligence risks, benefits and policy imperatives* (OECD Artificial Intelligence Papers No. 27). OECD Publishing. https://doi.org/10.1787/3f4e3dfb-en. Expert-informed policy paper identifying ten priority benefits, risks and policy imperatives, including cyber misuse, critical-system incidents and concentration of power.
8. OECD. (2024). *Framework on management of emerging critical risks* (OECD Public Governance Policy Papers No. 49). OECD Publishing. https://doi.org/10.1787/2f2eddd8-en. Seven-step process for risk identification, assessment, information sharing, maturity and gap assessment, recommendations, exercises, adaptable plans and implementation.
9. OECD. (2024). *Framework for anticipatory governance of emerging technologies* (OECD Science, Technology and Industry Policy Papers No. 165). OECD Publishing. https://doi.org/10.1787/0248ead5-en. Five interdependent elements: values, foresight and assessment, stakeholder engagement, adaptive regulation and international cooperation.
10. European Union Agency for Cybersecurity. (2024). *Foresight cybersecurity threats for 2030: Update*. https://doi.org/10.2824/349493. Cybersecurity foresight assessment updating the earlier threat study. [Publisher PDF](https://www.enisa.europa.eu/sites/default/files/2024-11/Foresight%20Cybersecurity%20Threats%20for%202030-Update-fullreport_en_0.pdf). CC BY 4.0 unless otherwise indicated.

## Strategic dependencies and economic resilience

11. World Economic Forum. (2025, December 16). *Four futures for the new economy: Geoeconomics and technology in 2030*. [Publisher](https://www.weforum.org/publications/four-futures-for-the-new-economy-geoeconomics-and-technology-in-2030). Four scenarios based on geopolitical stability and technology adoption; relevant to supply-chain dependencies, fragmentation and resilience.

## Existing repository resource

- [AI Scenarios 2030: A Practical Toolkit](../Frameworks/UK-Government-AI-Scenarios-2030.md) - August 2026 companion toolkit. [Official HTML](https://www.gov.uk/government/publications/ai-scenarios-2030-helping-policymakers-plan-for-the-future-of-ai/ai-scenarios-2030-a-practical-toolkit). Kept at its existing canonical path to avoid duplicate content and broken links.

## Global strategic and technology foresight

The regional discovery list adds 34 provisional records from Singapore, Japan, China, South Korea, Israel and the European Union. ENISA remains a single existing EU entry. These are discovery candidates, not independently verified bibliographic records; confirm original titles, authors, dates and working links before citing. Policy announcements and ongoing research programmes are distinguished from completed scenario studies.

| Region | Source (provisional title) | Type | Horizon | Language |
| --- | --- | --- | --- | --- |
| Singapore | [Thinking About Tomorrow: A Handbook for Strategic Foresight](https://www.csf.gov.sg/media-centre/thinking-about-tomorrow/) | Handbook | Not fixed | English |
| Singapore | [Scenario Planning Plus (SP+)](https://www.csf.gov.sg/our-work/our-approach/) | Methodology | Not fixed | English |
| Singapore | [Driving Forces 2040 Cards](https://www.csf.gov.sg/media-centre/csf-df-cards/) | Workshop resource | 2040 | English |
| Singapore | [Driving Forces 2035](https://www.strategygroup.gov.sg/media-centre/publications/driving-forces-cards-2035/) | Workshop resource | 2035 | English |
| Singapore | [Foresight 2024](https://www.csf.gov.sg/media-centre/foresight-series/) | Research series | Multiple | English |
| Singapore | [Update to Singapore's National AI Strategy](https://www.mddi.gov.sg/newsroom/update-to-singapore-s-national-ai-strategy--refreshed-priorities-to-harness-ai-for-the-public-good-factsheet/) | Policy | Not fixed | English |
| Singapore | [What Must Societies Reproduce When Robots Can Do Everything?](https://www.csf.gov.sg/media-centre/what-must-societies-reproduce-when-robots/) | Essay | Not fixed | English |
| Japan | [12th Science and Technology Foresight Survey - Comprehensive Report](https://www.mext.go.jp/b_menu/houdou/2025/1422310_00001.htm) | Research report | 2050 | Japanese |
| Japan | [12th Delphi Survey](https://www.mext.go.jp/b_menu/houdou/1332949_00002.htm) | Expert survey | 2055 | Japanese |
| Japan | [NISTEP Delphi Database](https://delphi-search.nistep.go.jp/) | Database | Multiple | Japanese |
| Japan | [AI Basic Plan](https://www8.cao.go.jp/cstp/ai/ai_plan/ai_plan.html) | Policy | Not fixed | Japanese / English |
| China | [China Engineering Science and Technology 2040: Technology Foresight Methodology](https://www.engineering.org.cn/sscae/CN/1160105490430615868) | Research article | 2040 | Chinese |
| China | [China Engineering Science and Technology 2040](https://www.nsfc.gov.cn/p1/3381/2821/92173.html) | Research programme | 2040 | Chinese |
| China | [China Engineering Science and Technology 2045](https://www.nsfc.gov.cn/p1/3381/2821/146556.html) | Research programme | 2045 | Chinese |
| China | [China Engineering Science and Technology 2035](https://www.cae.cn/cae/html/main/col2295/2025-07/02/20250702161243030893545_1.html) | Research series | 2035 | Chinese |
| China | [Toward 2035: 20 Fundamental Scientific Problems in Artificial Intelligence](https://doi.org/10.3724/j.issn.1000-3045.20260914003) | Research article | 2035 | Chinese |
| China | [AI+ Action Plan](https://www.miit.gov.cn/xwfb/szyw/art/2025/art_f8bd63905b384841a84e643c1b9455c7.html) | Policy | 2027-2035 | Chinese |
| China | [AI Trends, Key Challenges and Development Paths During the 15th Five-Year Plan](https://www.sic.gov.cn/sic/608/610/0731/20260731125025324228849_pc.html) | Analysis | 2026-2030 | Chinese |
| China | [AI-Driven Information Technology System Restructuring and Reconstruction](https://doi.org/10.16418/j.issn.1000-3045.20240919002) | Research article | 2050 | Chinese |
| South Korea | [Foresight and Future Strategy for S&T](https://www.kistep.re.kr/menu.es?mid=a20201000000) | Institutional methods | Not fixed | English |
| South Korea | [OECD Reviews of Innovation Policy: Korea 2023](https://www.oecd.org/en/publications/oecd-reviews-of-innovation-policy-korea-2023_bdcf9685-en/full-report/component-8.html) | Policy review | 2045 | English |
| South Korea | [Science and Technology Future Strategy 2045](https://stip.oecd.org/stip/interactive-dashboards/policy-initiatives/2025%2Fdata%2FpolicyInitiatives%2F99991589) | Policy record | 2045 | English |
| South Korea | [Korea AI Action Plan](https://www.mofa.go.kr/www/wpge/m_29685/contents.do) | Policy | 2026-2028 | Korean |
| South Korea | [Blueprint for Korea's Leap to AI G3](https://english.msit.go.kr/eng/bbs/view.do?bbsSeqNo=42&mId=4&mPid=2&nttSeqNo=1037&sCode=eng) | Policy | 2030 | English |
| Israel | [Beyond the Horizon 2025](https://www.gov.il/en/pages/horizonconference) | Conference resource | 2035 | English |
| Israel | [The Battle over Access to Artificial Intelligence](https://www.inss.org.il/publication/ai-next-challenge/) | Policy analysis | Not fixed | English |
| Israel | [National AI Strategic Programme - Knesset presentation](https://main.knesset.gov.il/news/pressreleases/pages/press09072026c.aspx) | Policy announcement | Not fixed | Hebrew |
| Israel | [National AI Headquarters flagship initiatives](https://www.gov.il/he/pages/spoke-ai040826) | Policy announcement | Not fixed | Hebrew |
| European Union | [The Futures of Artificial Intelligence](https://doi.org/10.2777/7322666) | Research report | Not verified | English |
| European Union | [2025 Strategic Foresight Report - Resilience 2.0](https://commission.europa.eu/strategy-and-policy/strategic-foresight/2025-strategic-foresight-report_en) | Foresight report | 2040+ | English |
| European Union | [Emerging Risks and Opportunities for EU Internal Security](https://publications.jrc.ec.europa.eu/repository/handle/JRC139674) | Research report | Not verified | English |
| European Union | [Internal Security and Law Enforcement in 2030](https://publications.jrc.ec.europa.eu/repository/handle/JRC142338) | Research report | 2030 | English |
| European Union | [Global Trends to 2040](https://publications.jrc.ec.europa.eu/repository/handle/JRC137474) | Foresight report | 2040 | English |
| European Union | [Strategic Foresight](https://commission.europa.eu/strategy-and-policy/strategic-foresight_en) | Institutional methods | Multiple | English |

The interactive catalog supports region filtering and exports verification status. New regional records are not scored in the coverage matrix until reviewed.

## Using the catalog

Editorial navigation: use the scenario reports to explore alternative futures, the safety report to ground capability and risk assumptions, the foresight toolkits to structure workshops, and the critical-risk and governance publications to inform policy adaptation. Use ENISA and WEF to broaden the discussion beyond AI-specific risks. These are complementary sources, not interchangeable methodologies. No probability or quantitative equivalence between scenario sets is asserted.

Related repository pages: [AI governance and assurance](../Frameworks/AI-Governance-and-Assurance.md), [UK AI risk management toolkit](../Frameworks/UK-Government-AI-Risk-Management-Toolkit.md), [Threat landscape](../Threat-Landscape/README.md), [Agentic SOC frameworks](../Frameworks/AI-for-Cyber-Defense-and-Agentic-SOC-Frameworks.md).

Catalog reviewed 2026-12-03 against publisher listings and abstracts. The annotations are not full-text systematic reviews.

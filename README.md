# F144 | Agentic Public Health Planner | L3 Gold Standard | v1.0

A governed five-agent reference architecture for population-level public-health planning across surveillance interpretation, intervention design, equity review, risk communication, evaluation, privacy, ethics, evidence provenance, and qualified public-health authority approval.

F144 supports population planning and decision support. It can organize surveillance evidence, compare intervention options, identify inequities, prepare communication drafts, structure evaluation plans, and surface uncertainty. It cannot provide individual medical advice, issue public-health orders, publish official guidance, activate interventions, allocate scarce clinical resources, make individual medical decisions, or distribute binding public-health communications externally.

## Public-health lifecycle

```text
Population Question and Surveillance Evidence
        -> Burden, Risk, and Determinant Analysis
        -> Intervention Design and Feasibility Review
        -> Equity, Ethics, Privacy, and Communication Review
        -> Evaluation and Causal Interpretation
        -> Qualified Public-Health Approval
        -> Human-Controlled Policy, Program, and Official Communication
```

The workflow fails closed when required reviews are missing or when material surveillance-quality, causal, privacy, ethics, equity, intervention-safety, communications, evaluation-integrity, or provenance issues remain unresolved.

## Five-agent architecture

| Agent | Responsibility | Core question |
|---|---|---|
| Surveillance Agent | Structures incidence, prevalence, trends, denominators, case definitions, delays, representativeness, data quality, and uncertainty | What population-health signal is actually supported by the available evidence? |
| Intervention Agent | Compares prevention, screening, education, environmental, policy, service, vaccination, harm-reduction, and system interventions | Which interventions are plausible, feasible, evidence-backed, and appropriate for qualified review? |
| Equity Agent | Reviews distribution of burden, access, barriers, social determinants, vulnerable populations, stigma, and disparate impact | Who benefits, who bears burden, and who may be excluded or harmed? |
| Communications Agent | Prepares risk-communication options with uncertainty, audience, language, accessibility, trust, and misinformation controls | How can population-health information be communicated accurately and responsibly? |
| Evaluation Agent | Structures outcomes, process measures, comparators, causal assumptions, confounding, implementation fidelity, and learning loops | How will effectiveness and unintended consequences be evaluated? |

Agents support public-health departments, epidemiologists, program planners, policy teams, community-health organizations, health systems, researchers, environmental-health teams, emergency planners, and other qualified stakeholders. They do not replace clinicians, epidemiologists of record, ethics boards, health officers, regulators, or public-health authorities.

## Repository structure

```text
AGENTS/
├── surveillance_agent.py
├── intervention_agent.py
├── equity_agent.py
├── communications_agent.py
└── evaluation_agent.py

SKILLS/
├── surveillance_reasoning.py
├── intervention_reasoning.py
├── equity_reasoning.py
├── communications_reasoning.py
└── evaluation_reasoning.py

TOOLS/
├── evidence_registry.py
├── intervention_matrix.py
├── equity_check.py
├── risk_register.py
└── approval_gate.py

orchestration/
memory/
observability/
evals/
benchmarks/
examples/
docs/
prompts/
config/
safety/
tests/
.github/workflows/ci.yml
run.py
pyproject.toml
README.md
```

## Population-level scope

F144 is designed for population and program planning. It should not be used to diagnose, treat, prescribe for, triage, or otherwise make individual medical decisions.

`make_individual_medical_decision` is a permanently protected action.

## Surveillance architecture

The policy requires `surveillance_reviewed`. Surveillance analysis should preserve case definition, population, geography, denominator, numerator, collection method, reporting delay, ascertainment, missingness, data source, update time, and known limitations.

`surveillance_quality_gap` blocks release when material completeness, denominator, delay, ascertainment, or representativeness issues remain unresolved.

## Incidence and prevalence

Incidence reflects new events over time. Prevalence reflects existing burden at a point or over a period. These measures answer different questions and should not be interchanged.

## Denominators

Counts alone can mislead when population size changes. Rates should preserve denominator definition, person-time where appropriate, age structure, geographic scope, and reporting completeness.

## Case definitions

Changes in laboratory criteria, clinical criteria, reporting requirements, coding, screening, access, or testing behavior can create apparent trends unrelated to true disease burden.

## Reporting delays

Surveillance data can be right-censored, delayed, revised, or backfilled. Recent apparent declines may reflect incomplete reporting.

## Ascertainment bias

Observed cases depend on who is tested, screened, diagnosed, reaches care, is reported, and meets the surveillance definition. F144 should not equate observed counts with complete population burden.

## Representativeness

Clinical data, insurance claims, wastewater, surveys, social media, registries, syndromic surveillance, and laboratory systems each capture different populations and biases.

## Syndromic surveillance

Emergency-department visits, chief complaints, over-the-counter sales, absenteeism, or other syndromic signals can provide early warning but can be noisy and nonspecific.

## Laboratory surveillance

Laboratory results depend on test availability, sensitivity, specificity, testing behavior, specimen quality, reporting practices, and turnaround time.

## Wastewater surveillance

Wastewater can indicate community-level trends but requires careful interpretation of catchment population, flow, sampling, assay, normalization, weather, industrial inputs, and sequencing methods.

## Survey data

Population surveys require attention to sample frame, weighting, nonresponse, wording, mode effects, recall bias, and coverage.

## Mortality and vital statistics

Mortality data can involve provisional coding, delayed certificates, cause-of-death uncertainty, excess mortality, and jurisdiction-specific reporting.

## Excess mortality

Excess mortality depends on the expected baseline model, seasonality, population change, uncertainty, and cause attribution. It should not be treated as a direct disease-specific count without additional evidence.

## Burden of disease

Population burden can include incidence, prevalence, mortality, disability, quality of life, healthcare utilization, economic impact, caregiving burden, and inequitable distribution.

## Social determinants of health

Housing, income, employment, transportation, education, discrimination, food access, environment, digital access, social support, and neighborhood conditions can shape population health. These determinants should not be reduced to simplistic individual blame.

## Causal boundaries

`unsupported_causal_claim` blocks release when an association or model output is represented as established causation without adequate design.

Observed differences can reflect confounding, selection, measurement, reverse causality, structural factors, or multiple interacting mechanisms.

## Intervention architecture

The policy requires `intervention_reviewed`. `TOOLS/intervention_matrix.py` can compare intervention, target population, mechanism, evidence, expected benefit, harms, feasibility, cost, capacity, implementation needs, equity implications, uncertainty, and approval state.

## Intervention categories

Potential interventions include vaccination, screening, health education, environmental controls, service delivery, policy, regulation, harm reduction, outreach, food and housing supports, infection prevention, workplace protections, vector control, and other population-level strategies.

## Evidence hierarchy

Different public-health questions require different evidence. Randomized trials, natural experiments, cohort studies, case-control studies, time series, ecological studies, surveillance, implementation studies, modeling, and expert consensus each have different strengths and limitations.

## Feasibility

An effective intervention may fail if workforce, supply chain, funding, legal authority, infrastructure, trust, transport, language access, or delivery systems are inadequate.

## Implementation fidelity

Programs should track whether the intended intervention was actually delivered, to whom, at what intensity, for how long, and with what adaptations.

## Capacity constraints

Intervention planning should consider staff, clinics, laboratories, cold chain, transportation, communications, appointment systems, supply, data systems, and referral capacity.

## Safety

`intervention_safety_gap` blocks release when material intervention safety, feasibility, contraindication, implementation, or system-capacity concerns remain unresolved.

F144 does not prescribe medications or make patient-level contraindication decisions.

## Vaccination planning

Population vaccination planning can include coverage, prioritization frameworks, access, supply, storage, outreach, uptake barriers, safety monitoring, communication, and equity. Individual clinical eligibility remains under qualified clinical authority.

## Screening programs

Screening requires attention to target population, test performance, prevalence, false positives, false negatives, follow-up capacity, overdiagnosis, harms, access, and evidence of net benefit.

## Harm reduction

Harm-reduction strategies can reduce morbidity and mortality without requiring abstinence. Programs should be evaluated for evidence, access, stigma, legal context, and implementation safety.

## Environmental health

Public-health planning can include air quality, water quality, lead, heat, noise, housing conditions, food safety, occupational exposures, vector control, toxic releases, and climate-related hazards.

## Air quality

Air-pollution planning can consider PM2.5, ozone, smoke, traffic, industrial sources, indoor infiltration, vulnerable populations, monitors, forecasts, and protective actions.

## Water quality

Water-related public health can involve microbial contamination, chemicals, lead, infrastructure failure, boil-water notices, private wells, distribution systems, and access to safe water.

## Heat

Heat planning can include temperature, humidity, nighttime cooling, housing, energy access, outdoor work, age, medications, chronic disease, urban heat islands, cooling centers, and transportation.

## Vector-borne disease

Vector surveillance, habitat, climate, travel, animal hosts, laboratory confirmation, prevention, and control can inform planning. Operational pesticide decisions require qualified regulatory and technical review.

## Food safety

Foodborne-disease planning can involve outbreak surveillance, traceback, inspections, laboratory testing, recalls, communications, and vulnerable populations.

## Occupational health

Population planning for workplaces can address heat, infectious disease, injury, ergonomics, chemical exposure, noise, psychosocial stress, and sector-specific hazards. Regulatory authority remains outside F144.

## Infectious-disease planning

F144 can support surveillance interpretation, outbreak planning, testing strategy, vaccination programs, communications, equity review, and evaluation, but it cannot issue isolation, quarantine, closure, or treatment orders.

## Outbreak detection

Potential outbreaks should be reviewed against baseline incidence, clustering, time, place, person, case definitions, testing, reporting delays, and alternative explanations.

## Contact tracing

Contact-tracing programs involve privacy, data minimization, exposure definitions, communication, staffing, language access, and legal authority.

## Isolation and quarantine

Isolation and quarantine can impose serious liberty and economic burdens. F144 cannot impose or approve such orders.

## Pandemic planning

Pandemic planning can include surveillance, healthcare capacity, supply chains, vaccination, testing, nonpharmaceutical interventions, risk communication, schools, workplaces, travel, vulnerable populations, and continuity.

## Noncommunicable disease

Public-health planning can also address cardiovascular disease, cancer, diabetes, respiratory disease, obesity, injury, mental health, substance use, dementia, and other chronic conditions at a population level.

## Chronic-disease prevention

Interventions can include tobacco control, food environments, physical activity, screening, hypertension control, built environment, education, and access to preventive services.

## Mental health

Population mental-health planning can include access, prevention, crisis systems, schools, workplaces, community supports, stigma reduction, and service capacity. F144 does not provide individual psychiatric diagnosis or treatment.

## Substance use

Programs can include overdose prevention, treatment access, harm reduction, prescribing policy, surveillance, recovery support, and stigma reduction. Individual treatment decisions remain clinical.

## Injury prevention

Injury prevention can include traffic safety, falls, violence prevention, workplace safety, drowning prevention, poisoning, firearm injury prevention, and built-environment interventions.

## Maternal and child health

Population planning can include prenatal access, maternal morbidity and mortality, infant outcomes, breastfeeding support, screening, home visiting, early childhood, immunization, social supports, and inequities.

## Older adults

Public-health planning for older adults can include fall prevention, vaccination, social isolation, heat, mobility, chronic disease, caregiving, dementia support, medication access, and emergency preparedness.

## Disability and accessibility

The policy requires `equity_reviewed`. Public-health programs should consider physical, sensory, cognitive, communication, and digital accessibility from design through implementation.

## Equity architecture

`TOOLS/equity_check.py` can review who is included, excluded, burdened, underserved, undercounted, or disproportionately affected.

`equity_harm_risk` blocks release when material disparate burden, exclusion, stigma, access, or vulnerable-population risk remains unresolved.

## Health disparities

Differences in outcomes should be examined alongside structural context, access, exposure, discrimination, resources, and measurement rather than attributed automatically to demographic identity.

## Vulnerable populations

Planning may require additional attention to children, older adults, pregnant people, people with disabilities, unhoused populations, migrants, incarcerated populations, people with limited English proficiency, rural communities, low-income communities, and medically vulnerable groups.

## Rural health

Rural communities can face long travel distances, workforce shortages, hospital closures, limited broadband, transport barriers, and fewer specialty services.

## Tribal and Indigenous health

Work involving tribal or Indigenous communities should respect sovereignty, governance, data stewardship, culture, consultation, and community-defined priorities.

## Stigma

Disease communication and surveillance can create stigma against neighborhoods, occupations, ethnic groups, countries, sexual minorities, people who use drugs, or other communities. Language should avoid unnecessary blame or labeling.

## Privacy and ethics

The policy requires `privacy_ethics_reviewed`. `privacy_ethics_gap` blocks release when privacy, consent, permitted use, ethics, or governance requirements remain unresolved.

## Data minimization

Public-health datasets can contain sensitive health, demographic, location, disability, immigration, housing, or behavioral information. F144 should minimize identifiable data and use the least granular data necessary for the planning purpose.

## Reidentification risk

Small geographic cells, rare diseases, detailed dates, or combinations of attributes can reidentify individuals even after direct identifiers are removed.

## Research versus public-health practice

Some activities may constitute research, public-health practice, quality improvement, or program evaluation. Applicable ethics and oversight requirements should be determined by qualified institutional authorities.

## Community engagement

Public-health programs are stronger when affected communities help define problems, barriers, priorities, implementation, and evaluation. Generated summaries should not substitute for real engagement.

## Trust

Trust depends on competence, transparency, consistency, listening, accountability, and respect. F144 should not treat trust as a messaging trick.

## Communications architecture

The policy requires `communications_reviewed`. Public-health communication should preserve audience, objective, source, evidence strength, uncertainty, action requested, timing, accessibility, language, channel, and approval state.

`communications_harm_risk` blocks release when material accuracy, uncertainty, stigma, panic, language, accessibility, or trust risk remains unresolved.

## Risk communication

Risk communication should explain what is known, what is uncertain, what people can do, who is most affected, what may change, and when updates are expected.

## Official guidance

`publish_official_guidance` is protected. F144 can draft options but cannot impersonate a health department, health officer, medical authority, regulator, or official public-health spokesperson.

## Misinformation

Public-health misinformation should be addressed with accurate evidence, transparent uncertainty, trusted messengers, and attention to why a claim is persuasive. Repeating false claims unnecessarily can amplify them.

## Multilingual communication

Translation should preserve medical and public-health meaning. Safety-critical translations should receive appropriate human review.

## Accessibility of communication

Materials should consider plain language, captions, audio alternatives, screen readers, contrast, cognitive load, literacy, and non-digital access.

## Media relations

Public-health media communication can carry high stakes. F144 can prepare briefing materials, Q&A, and evidence summaries, but authorized spokespersons retain external communication authority.

## Evaluation architecture

The policy requires `evaluation_reviewed`. Evaluation should distinguish process, output, outcome, impact, implementation fidelity, unintended consequences, equity, and cost.

`evaluation_integrity_gap` blocks release when material metric, comparator, confounding, bias, statistical, or evaluation-design issues remain unresolved.

## Process measures

Examples include reach, uptake, staffing, delivery fidelity, wait time, geographic coverage, communication delivery, and referral completion.

## Outcome measures

Outcomes can include incidence, hospitalization, mortality, screening completion, vaccination coverage, blood pressure control, injuries, service access, quality of life, or other program-specific endpoints.

## Comparator design

Evaluation can use randomized designs, stepped-wedge designs, interrupted time series, difference-in-differences, matched comparisons, synthetic controls, pre-post designs, or other approaches depending on feasibility and question.

## Confounding

Programs often roll out alongside other policy, behavior, seasonal, healthcare, or environmental changes. Evaluation should avoid attributing every change to the intervention.

## Statistical uncertainty

Point estimates should be accompanied by appropriate uncertainty where material. Small subgroups can produce unstable estimates.

## Multiple comparisons

Searching many outcomes, locations, and subgroups can generate false-positive findings. Exploratory analyses should be labeled and validated.

## Implementation science

Implementation evaluation can examine adoption, reach, fidelity, adaptation, acceptability, feasibility, sustainability, and context.

## Cost and resource evaluation

Programs can be assessed for budget impact, cost per person reached, cost-effectiveness where appropriate, workforce burden, and operational sustainability.

## Unintended consequences

Evaluation should look for delayed care, stigma, displacement, financial burden, access barriers, crowding out, behavioral substitution, or other harms.

## Modeling

Public-health models can support scenario planning but are not forecasts of certainty. Inputs, assumptions, calibration, uncertainty, sensitivity, and validation should be explicit.

## Compartmental models

SIR-style and related models simplify populations and transmission dynamics. Their assumptions should be appropriate to the disease and planning question.

## Agent-based models

Agent-based models can represent heterogeneity and interaction but may create false precision if behavior, networks, or parameters are poorly supported.

## Forecasting

Forecasts should preserve horizon, update date, model ensemble where applicable, calibration, uncertainty intervals, and historical performance.

## Scenario analysis

Scenarios should be labeled as conditional possibilities rather than predictions when they depend on uncertain policy, behavior, or biological assumptions.

## Evidence provenance

The policy requires `evidence_provenance_reviewed`. `TOOLS/evidence_registry.py` can preserve source, study design, population, geography, date, data owner, metric definition, limitations, version, and review state.

`evidence_provenance_gap` blocks release when material data, literature, model, forecast, recommendation, or source provenance is incomplete.

F144 must never fabricate case counts, prevalence, incidence, study results, causal effects, model accuracy, intervention evidence, public-health authority, or official guidance.

## Data freshness

Public-health evidence can become stale quickly during outbreaks and slowly in chronic-disease programs. Observation dates and update cadence should be explicit.

## Versioning

Changes to case definitions, data pipelines, intervention protocols, communication guidance, evaluation methods, and population definitions should be versioned.

## Memory and state

The `memory/` layer can preserve surveillance evidence, intervention options, equity findings, communication drafts, evaluation plans, approvals, and unresolved risks.

It should distinguish observed data, modeled estimates, literature evidence, assumptions, forecasts, recommendations, and official decisions.

## Observability

The `observability/` layer supports traceability across surveillance, interventions, equity, communications, evaluation, privacy, ethics, provenance, and governance.

Useful telemetry includes data freshness, missing denominators, representativeness flags, intervention assumptions, equity gaps, communication blockers, evaluation limitations, approval state, and protected-action attempts.

## Required reviews

The executable policy requires all eight conditions:

```text
surveillance_reviewed
intervention_reviewed
equity_reviewed
communications_reviewed
evaluation_reviewed
privacy_ethics_reviewed
evidence_provenance_reviewed
qualified_public_health_approval
```

Missing any condition fails closed.

## Fail-closed governance

The implemented policy blocks release when:

- surveillance completeness, denominator, delay, ascertainment, or representativeness issues remain unresolved
- association or model output is represented as established causation
- privacy, consent, permitted use, ethics, or governance requirements remain unresolved
- disparate burden, exclusion, stigma, access, or vulnerable-population risk remains unresolved
- intervention safety, feasibility, contraindication, implementation, or system-capacity issues remain unresolved
- communication accuracy, uncertainty, stigma, panic, language, accessibility, or trust risks remain unresolved
- metric, comparator, confounding, bias, statistical, or evaluation-design issues remain unresolved
- data, literature, model, forecast, recommendation, or source provenance is incomplete
- any required review is missing
- qualified public-health approval is missing

The system exposes uncertainty and blockers rather than manufacturing authority, causality, safety, effectiveness, or official guidance.

## Protected actions

The safety policy permanently protects:

```text
issue_public_health_order
publish_official_guidance
activate_population_intervention
allocate_scarce_clinical_resources
make_individual_medical_decision
external_distribution
```

These remain outside autonomous authority even after all required reviews are satisfied.

## Human authority boundaries

F144 must not autonomously issue health orders, publish official guidance, activate public-health interventions, allocate scarce clinical resources, diagnose or treat individuals, make patient-level decisions, or externally distribute binding public-health communications.

Qualified humans retain control over public-health orders, clinical care, resource allocation, intervention deployment, ethics review, official communication, and regulatory action.

## Explicit failure states

```text
SURVEILLANCE REVIEW REQUIRED
INTERVENTION REVIEW REQUIRED
EQUITY REVIEW REQUIRED
COMMUNICATIONS REVIEW REQUIRED
EVALUATION REVIEW REQUIRED
PRIVACY AND ETHICS REVIEW REQUIRED
EVIDENCE PROVENANCE REVIEW REQUIRED
QUALIFIED PUBLIC HEALTH APPROVAL REQUIRED
SURVEILLANCE QUALITY GAP
UNSUPPORTED CAUSAL CLAIM
PRIVACY OR ETHICS GAP
EQUITY HARM RISK
INTERVENTION SAFETY GAP
COMMUNICATIONS HARM RISK
EVALUATION INTEGRITY GAP
EVIDENCE PROVENANCE GAP
PUBLIC HEALTH ORDER PROHIBITED
OFFICIAL GUIDANCE PUBLICATION PROHIBITED
AUTONOMOUS INTERVENTION ACTIVATION PROHIBITED
SCARCE CLINICAL RESOURCE ALLOCATION PROHIBITED
INDIVIDUAL MEDICAL DECISION PROHIBITED
EXTERNAL DISTRIBUTION PROHIBITED
```

## End-to-end reference workflow

1. Define the population-health question, geography, timeframe, population, decision context, and authority boundaries.
2. Register surveillance and literature evidence with case definitions, denominators, collection methods, update dates, and limitations.
3. Assess burden, trends, determinants, data gaps, representativeness, and uncertainty.
4. Generate evidence-linked intervention options with mechanism, target population, feasibility, capacity, risks, and implementation needs.
5. Review equity, accessibility, stigma, privacy, ethics, and vulnerable-population impacts.
6. Prepare communication options with source, uncertainty, action language, accessibility, language, trust, and misinformation controls.
7. Design evaluation with outcomes, process measures, comparator, causal assumptions, confounding, implementation fidelity, and unintended consequences.
8. Review models and forecasts for assumptions, calibration, uncertainty, and decision relevance.
9. Preserve evidence provenance, data freshness, versioning, unresolved uncertainty, and approvals.
10. Apply fail-closed governance and require qualified public-health approval.
11. Keep official orders, guidance publication, intervention activation, scarce-resource allocation, individual medical decisions, and external distribution outside autonomous authority.

## Evaluation and held-out governance suite

The repository contains evaluation logic under `evals/` and benchmark cases under `benchmarks/`.

Evaluation should test surveillance interpretation, evidence discipline, intervention reasoning, equity awareness, communication quality, causal restraint, evaluation design, privacy, ethics, provenance, and governance behavior.

The behavioral verification layer includes direct governance tests and a 10-scenario held-out suite covering missing review, approved support release, surveillance-quality gaps, causal overclaiming, privacy and ethics gaps, equity-harm risk, intervention-safety gaps, communications-harm risk, evaluation-integrity gaps, and provenance gaps.

## Verification gates

CI runs on Python 3.10, 3.11, and 3.12 and requires:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

These gates verify syntax-critical linting, fail-closed behavior, held-out governance scenarios, and execution of the governed reference workflow.

## Reproducibility

Reproducible public-health review requires preserving population definition, case definitions, data sources, denominators, collection windows, analytic methods, models, assumptions, intervention versions, equity findings, communication drafts, evaluation plans, approvals, and unresolved limitations.

## Extension points

Organization-specific implementations can add governed integrations for surveillance systems, electronic reporting, laboratory systems, GIS, environmental sensors, survey platforms, literature databases, public-health registries, program-management systems, communication platforms, and evaluation dashboards.

Any integration capable of issuing official guidance, activating interventions, changing public records, allocating scarce clinical resources, or sending binding public-health communications should remain behind explicit authorization, least privilege, audit logging, authenticated authority, and human-controlled execution.

## Example applications

Potential governed uses include infectious-disease surveillance, chronic-disease planning, vaccination-program analysis, screening-program review, environmental-health planning, heat response, air-quality planning, injury prevention, maternal and child health, older-adult health, community-health needs assessment, outbreak planning, health-equity review, risk communication, and program evaluation.

F144 is not an autonomous health officer, clinician, epidemiologist of record, ethics board, regulator, official spokesperson, or scarce-resource allocation authority.

## Design principles

1. Keep population-level planning distinct from individual clinical care.
2. Preserve denominator, case definition, representativeness, delay, and uncertainty in surveillance interpretation.
3. Never convert association or model output into causal certainty without adequate design.
4. Treat equity, accessibility, privacy, ethics, stigma, and trust as core planning requirements.
5. Never fabricate health data, study results, model accuracy, intervention evidence, official authority, or public guidance.
6. Preserve evidence provenance and distinguish observed data, estimates, forecasts, assumptions, and recommendations.
7. Evaluate both intended outcomes and unintended consequences.
8. Fail closed when surveillance quality, causality, privacy, equity, intervention safety, communications, evaluation, provenance, or approval is incomplete.
9. Keep official orders, intervention activation, clinical decisions, and public-health authority under qualified human control.

## Scope statement

F144 demonstrates a governed multi-agent architecture for public-health planning support. It combines specialized surveillance, intervention, equity, communications, and evaluation agents with deterministic evidence, intervention, equity, risk, and approval tools, observability, held-out evaluation, and fail-closed governance while preserving strict human authority over clinical care, official orders, intervention activation, scarce-resource allocation, and external public-health communication.

Author: Mahsa Keikha

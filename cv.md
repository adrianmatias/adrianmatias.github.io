# ADRIAN MATIAS

aadrian.mat@gmail.com | +34 654 435 598 | [taoaieng.io](https://taoaieng.io/) | [principles](https://taoaieng.io/principles/) | [pub](https://taoaieng.io/pub/) | [github](https://github.com/adrianmatias) | [linkedin](https://linkedin.com/in/adrianmatiasdiez)
*León, Spain · Remote*

---

## PROFILE

Machine learning and AI engineer with 11 years of experience taking systems from problem framing to production operation. Work spans classical ML, deep learning, NLP, and LLM/agentic systems across fintech, financial news, telecom risk, enterprise software evaluation, press distribution, and mobile advertising. Practice centers on defining decision criteria before modelling, choosing the simplest reliable mechanism (deterministic logic, classical ML, deep learning, or generative models), enforcing domain schemas and modular boundaries, evaluating under sparse or absent ground truth, and maintaining offline/online parity and correctness gates.

---

## EXPERIENCE

### Senior AI Engineer
**Big Four firm (via Cavendish)** · [cavendish-professionals](https://www.linkedin.com/company/cavendish-professionals/) | León, Spain · Remote | May 2026 - Sep 2026

One of three senior AI engineers on VET, an enterprise software vendor-evaluation platform combining unstructured document ingestion and domain-expert scoring workshops.

**Key Contributions**

- Built the workshop-scoring lane: domain-expert workbook parser, vendor matching, band placement, tier-weighted averaging, and a deterministic roll-up in which evaluator ratings replace model scores while the model summarizes where evaluators diverge.
- Made provenance a property of the output: generated assessment statements and metrics cite and point back to raw source documents for direct audit.
- Introduced domain-driven, schema-driven, and spec-driven development: business requirements kept as a contract artifact, Pydantic wire schemas defining the domain boundary, and automated CI correctness gates (per-file type baselines, complexity ratchet, mutation tests, required status checks).
- Operated agentic coding on the shared codebase as a measured practice, with cost and turns tracked per model tier, pull requests kept small and reviewable, and reviews on about half of teammates' pull requests.

### Data Scientist → DS Technical Lead
**Appodeal** · [appodeal.com](https://appodeal.com) | León, Spain · Remote | Dec 2024 - Jan 2026

Install-prediction systems for mobile user acquisition: unified transformer modelling, cold start, user embeddings, Bayesian evaluation, train/serve parity, and production pipelines. Promoted to DS Technical Lead in December 2025.

**Key Contributions**

- Unified fragmented per-advertiser and per-platform install models into a single custom PyTorch transformer architecture, rolled out across Android CPI and iOS, for about 30% better eCPI in 2025 Q2. The Spark feature pipeline also went from about 10 hours to 2.5.
- Designed the model as composable projections: feature groups, the user embedding, and the frozen affinity-tower projection enter the transformer as tokens, so a new data source is added as new tokens.
- Implemented a Bayesian evaluation framework for scarce rewards to compare candidates on expected business outcomes and risk spread rather than point estimates, paired with a staged challenger-to-champion promotion funnel.
- Built advertiser cold-start onboarding two ways: cold-advertiser masking validated in a held-out-advertiser live ablation, and transfer learning through an affinity tower trained on broader install interactions. In a controlled single-advertiser live pilot the tower lowered eCPI by about a fifth and roughly doubled installs, with better calibration.
- Diagnosed train/serve parity gaps between Databricks training and the Rust serving path: built an impression-replay validator and a discrepancy classifier that isolated the root causes (null handling before scaling, case-sensitive category lookups), then codified parity as automated Databricks unit tests.

<!-- pagebreak -->

### Senior Data Scientist
**Quant AI Lab** · [quant.global](https://quant.global) | León, Spain · Remote | Jul 2024 - Dec 2024

Applied ML delivery, technical scoping, stakeholder alignment, and model productivization for client projects.

**Key Contributions**

- Diagnosed and repaired an underperforming client utility-fraud detection and ranking system, fixing defects in data ingestion, feature engineering, and pipeline architecture.
- Led development of a real-time credit card fraud classifier: variational autoencoder reconstruction error as the anomaly signal, combined with LightGBM on Dask. A public sample pipeline (CatBoost, Isolation Forest) is at [ml-sandbox/tx_class](https://github.com/adrianmatias/ml-sandbox/tree/master/tx_class).

### Senior Data Scientist
**Chartboost** · [chartboost.com](https://chartboost.com) | León, Spain · Remote | Jun 2023 - Jun 2024

Ad ranking and reinforcement learning for in-app mobile advertising.

**Key Contributions**

- Extended and monitored a Bayesian-bandit ranking policy with offline/online evaluation tooling for delayed, sparse rewards.
- Built a two-tower neural ranking model and conducted post-mortems on adversarial DSP dynamics and model feedback loops.

### Machine Learning Engineer
**RavenPack** | León, Spain · Remote | Mar 2022 - Jan 2023

Text analytics, NLU, and semantic search over large-scale financial news; MLOps and reproducibility.

**Key Contributions**

- Co-owned document similarity: implemented long-text fingerprinting for near-duplicate detection and constructed the golden evaluation set.
- Built an active-learning proof of concept for learn-to-rank using uncertainty sampling on LightGBM, evaluated as ranking gain per acquired label against a random baseline.
- Simplified a few-shot search personalization architecture.

#### Earlier Roles & Freelance

| | |
|---|---|
| **Numbrs** · *Machine Learning Engineer* *Aug 2020 - Oct 2021*<br>Reporting to the CTO, took ownership of the ML products built by a team of three data scientists: transaction categorization with deep learning and active learning, shadow validation, and multi-country rollout. | **Stratio BD** · *Data Scientist* *Aug 2019 - Aug 2020*<br>Consulting projects for banking and energy clients: propensity and churn pipelines on Spark; joint work on BERT and graph enterprise email segmentation; Elasticsearch/Flask service. |
| **DOCOMO Digital** · *Data Scientist* *Apr 2017 - Aug 2019*<br>Unsupervised fraud detection (behaviour clustering, outlier scoring) and contribution to default-payment scoring on Scala/Spark. | **Digilant** · *Machine Learning Engineer* *Jun 2015 - Apr 2017*<br>Lead author on Shapley-value multi-touch attribution; Consumer Persona modelling on Scala/Spark, Redshift, and AWS. |
| **IEBS School** · *Teacher* *Oct 2019 - Oct 2021*<br>Masterclasses on Big Data, ML, and applied AI. | **Freelance** · *Data Scientist / ML Engineer* *Mar 2022 - Jun 2025*<br>Print-run forecasting for a magazine publisher: framed the problem with the operations team, then CatBoost quantile models with stockout risk, SHAP insights, and a Dockerized forecasting job. |
| **Engineering & Teaching** *2007 - 2015*<br>Tunnel Site Engineer at Obras Subterráneas (2007-2009): NATM rail tunnels on EUR 40-80M projects; site planning and control, drill-and-blast design, crews of up to 20, daily work with contractors and third-party surveillance. Maths and science tutoring in London (2011-2015). | |

<!-- pagebreak -->

## SKILLS

| **Core Technologies** | **ML, NLP & Agentic AI** |
| --- | --- |
| Python, SQL, Scala, PyTorch, LightGBM, CatBoost, Polars, Dask, ONNX, FastAPI, Pydantic, PostgreSQL, Elasticsearch, PySpark, Databricks, Redshift, AWS (S3, EMR, SQS, DynamoDB), Azure / AKS, Docker, MLflow, Git, GitHub Actions, local inference (Ollama, llama.cpp) | Problem framing and baselines, LLMs, RAG, agentic workflows and orchestration (LangChain, LangGraph, MCP), document extraction and provenance, structured outputs, evaluation without clean labels (golden sets, Ragas, human-in-the-loop, hidden folds, calibration), deep learning (transformers, embeddings, autoencoders, transfer learning), NLP, ranking, fraud and anomaly detection, Bayesian bandits/RL, active learning, train/serve parity and monitoring |
| **Architecture & Engineering** | **Delivery** |
| Domain-Driven Design, typed wire schemas, AST-checked ontologies, Clean Architecture / OOP modular boundaries, deterministic CI correctness gates, mutation testing, reproducible pipelines, cross-family model review | Technical scoping, domain-expert alignment, stakeholder communication, code review, simplification, production handover |

---

## SELECTED PROJECTS & PUBLIC WRITING

- **opo, exam preparation product** ([opo.taoaieng.io](https://opo.taoaieng.io/)): Live product for three Spanish civil-service exams, built and run alone. Official legislation and past exams are compiled into a cited corpus (no RAG); a diagnostic drives a personalised study plan; Stripe checkout triggers delivery from a self-hosted service with no operator. Each exam is a configuration on one factory; item-bank generation runs as human-gated LangGraph loops; internal tools moved from an MCP server to plain CLI; 14 deterministic CI gates, an end-to-end merge test, and a domain ontology rendered from the code.
- **ini, agentic engineering standard** ([github.com/adrianmatias/ini](https://github.com/adrianmatias/ini), [map](https://taoaieng.io/pub/infog/ini/)): Plain-file standard and Python CI harness distilled from opo: domain schemas, OOP modular boundaries, an AST-rendered domain ontology, cross-family review, and 13 witness-proven deterministic gates.
- **pub, essays & technical maps** ([taoaieng.io/pub](https://taoaieng.io/pub/)): Self-contained technical writing and sourced maps, including *From Ambiguity to a Trusted AI System* (ML and agentic deployment playbook), *Closing Doors* (out-of-fold agent evaluation), and *Closed AI vs. Sovereign AI*.
- **RAG Blog System** ([ml-sandbox/ragblog](https://github.com/adrianmatias/ml-sandbox/tree/master/ragblog)): Local-first RAG over a 15-year archive (52 posts, 904 chunks) on a single 16 GB GPU (Ollama, Qwen3, ChromaDB), evaluated with Ragas against a cloud frontier model.
- **The Mirror** ([github.com/adrianmatias/the-mirror](https://github.com/adrianmatias/the-mirror)): Compiled Markdown knowledge repository (llm-wiki) maintaining persistent cross-session agent context.
- **tx_class & the-real-mle-challenge** ([tx_class](https://github.com/adrianmatias/ml-sandbox/tree/master/tx_class), [the-real-mle-challenge](https://github.com/adrianmatias/the-real-mle-challenge)): Real-time credit card fraud API (CatBoost + Isolation Forest, FastAPI, Docker, RayServe) and dev-to-production ML refactor.
- **not the tao** ([youtube.com/@notTheTaoWithAdrianMatias](https://youtube.com/@notTheTaoWithAdrianMatias)): Solo series on simplicity, ML systems, local AI, and ontology.

---

## EDUCATION & SELECTED COURSES

| | |
|---|---|
| **MSc Geological Engineering** · University of Oviedo (2010-2012) *(thesis: finite-element analysis of tunnel supports, Vega del Ciego rail tunnel)*<br>**Degree in Mining & Energy Engineering** · University of León (2012) *(final project: drill-and-blast design for the same tunnel)*<br>**BSc Mining Engineering** · University of León (2003-2007) | Claude Code: Agentic Coding (2026) · MLOps Specialization (2021) · Deep Learning Specialization (2016) · Structuring ML Projects (2018) · PyTorch Siamese Networks (2022) · Apache Spark for Scalable ML (2015) · Functional Programming in Scala (2017) · MITx Analytics Edge &amp; Python CS (2014) |

---

*References available on request*

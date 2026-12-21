# ADRIAN MATIAS

aadrian.mat@gmail.com | +34 654 435 598 | [taoaieng.io](https://taoaieng.io/) | [principles](https://taoaieng.io/principles/) | [pub](https://taoaieng.io/pub/) | [github](https://github.com/adrianmatias) | [linkedin](https://linkedin.com/in/adrianmatiasdiez)
*León, Spain · Remote*

---

## PROFILE

Machine Learning and AI Engineer with 11 years of experience deciding what correct means before building: turning ambiguous business problems into lean software that teams can measure, verify, and run in production. Builds the open-source [Sovereign Triad (ini, phi, sah)](https://taoaieng.io/pub/infog/triad/) for AI engineering: structured LLM extraction, Pydantic contracts, deterministic CI gates, custom agent harnesses, and reproducible evaluation. A decade of production ML includes install modeling as DS Technical Lead at Appodeal (about 30% better eCPI in 2025 Q2), a client fraud rescue and real-time card-fraud pipeline at Quant AI Lab, and ad ranking at Chartboost. Works directly with clients and executives across consulting, CTO reporting, and freelance delivery; operates a solo AI product (opo) and communicates technical work through teaching, essays, and a solo podcast.

---

## EXPERIENCE

### Senior AI Engineer
**Big Four firm (via Cavendish)** · [cavendish-professionals](https://www.linkedin.com/company/cavendish-professionals/) | León, Spain · Remote | May 2026 - Sep 2026

One of three senior AI engineers on VET, an internal enterprise software vendor-evaluation platform combining unstructured document ingestion and domain-expert scoring workshops.

**Key Contributions**

- Contributed to declarative Pydantic output contracts and post-call quote provenance verification over full vendor document context, declining a RAG layer where full text fit inside the prompt budget.
- Built the Mode 1 workshop-scoring lane: domain-expert workbook parser, vendor matching, band placement, deterministic human-score rollup replacing model scores, and evaluator-divergence summaries; excluded No-Supporting-Data entries from deterministic weighted averages.
- Anchored business requirements as verifiable repository contracts and added PR-enforced CI gates (contract alias checks, complexity and coverage checks, mutation pilot) to prevent specification drift across AI-assisted development.
- Shipped in small reviewable PRs with per-tier AI coding cost tracking, reviewing roughly half of teammates' pull requests.
- Worked on the backend against VET's TypeScript-based frontend, where the typed Pydantic contracts and per-component surface checks aligned with the frontend types.

### Data Scientist → DS Technical Lead
**Appodeal** · [appodeal.com](https://appodeal.com) | León, Spain · Remote | Dec 2024 - Jan 2026

Install-prediction systems for mobile user acquisition: owned the click-install model line from April 2025 and promoted to DS Technical Lead in December 2025.

**Key Contributions**

- Unified fragmented per-advertiser and per-platform install models into one custom PyTorch attention/transformer architecture over 90-day event history across Android CPI and iOS, delivering about 30% better eCPI in 2025 Q2 (verified via training-window ablation); also cut the Databricks Spark feature pipeline from about 10 hours to two and a half hours.
- Designed the model around composable projections (feature groups, user embeddings, and frozen affinity-tower tokens entering the transformer) so new data sources integrate as new tokens.
- Built a Bayesian Gamma/Beta evaluation framework and staged Challenger/Champion promotion protocol to compare candidates on expected business outcomes and risk spread under sparse rewards.
- Built advertiser cold-start onboarding via cold-advertiser masking ablations and a frozen affinity-tower transfer pilot that lowered eCPI by about a fifth and roughly doubled installs with tighter calibration (controlled single-advertiser pilot).
- Diagnosed offline/online train-serve parity skew between Databricks Python training and the Rust ONNX serving path via impression-replay validation and automated parity tests.
- Onboarded junior and senior new hires through recorded technical sessions (AdTech ecosystem, install model and transformer migration, data/feature/deployment pipelines, relationship with win-rate and revenue models, and live test-campaign experimentation) and authored reusable Confluence/wiki onboarding checklist plans.

<!-- pagebreak -->

### Senior Data Scientist
**Quant AI Lab** · [quant.global](https://quant.global) | León, Spain · Remote | Jul 2024 - Dec 2024

Applied ML delivery, technical scoping, stakeholder alignment, and model productivization for client projects.

**Key Contributions**

- Co-led with a teammate the rescue of an underperforming client utility-fraud detection and ranking system: fixed data-ingestion, feature-engineering, and AWS EMR/Spark/Athena/S3 pipeline defects, trained a CatBoost ranker (89% out-of-time test AUC-ROC over a 4-month holdout, with confirmed field-inspection hit rate improving from 63% to 84% across roughly 350 inspections vs the prior ensemble), and built supervised residual error inspection isolating a live train/serve feature skew.
- Built a real-time credit card fraud classifier combining a PyTorch deep autoencoder (HashingVectorizer count features and reconstruction error as anomaly signal) with LightGBM on Dask and FastAPI/Docker/Ray Serve for a client project (separate public sample pipeline with CatBoost and Isolation Forest at [ml-sandbox/tx_class](https://github.com/adrianmatias/ml-sandbox/tree/master/tx_class)).

### Senior Data Scientist
**Chartboost** · [chartboost.com](https://chartboost.com) | León, Spain · Remote | Jun 2023 - Jun 2024

Ad ranking, evaluation, and recommender systems on the DSP Ad & Creative Ranking team.

**Key Contributions**

- Prototyped a two-tower creative ranking model in TensorFlow Ranking and TensorFlow Recommenders and helped shape ad-ranking, Bayesian bandit evaluation, and recommender-system designs.
- Proposed and implemented an offline bandit simulator using past and future installs under simulated impression exploration and exploitation, and proposed policy-siloed histories to avoid mixing arm exploration across online experiments.
- Onboarded junior and senior new hires onto the DSP ranking stack and experimentation workflows.

### Machine Learning Engineer
**RavenPack** | León, Spain · Remote | Mar 2022 - Jan 2023

Text analytics, NLU, and semantic search over large-scale financial news; MLOps and reproducibility.

**Key Contributions**

- Owned and validated the few-shot personalized search system handed over by the outgoing ML lead (accountable for evaluation feedback loops and production readiness), proposing a decoupled simplification using pretrained sentence-transformers and cosine similarity over accepted and rejected feedback.
- Co-owned document similarity: designed self-supervised disturbance datasets, sentence-transformers embedding pipelines, and a golden-set retrieval/ranking evaluation harness (mAP@k, NDCG, Spearman) on DVC and ZenML.
- Built an active-learning PoC for learning-to-rank (LightGBM LambdaRank, uncertainty sampling, GroupKFold query-id leakage guards) measuring NDCG@10 gain per acquired label against random baselines.

#### Earlier Roles & Freelance

| | |
|---|---|
| **Numbrs** · *Machine Learning Engineer* *Aug 2020 - Oct 2021*<br>Reporting to the CTO, took ownership of the ML products built by a team of three data scientists: transaction categorization with deep learning and active learning, shadow validation, and multi-country rollout. | **Stratio BD** · *Data Scientist* *Aug 2019 - Aug 2020*<br>Consulting projects for banking and energy clients: propensity and churn pipelines on Spark; joint work on BERT and graph enterprise email segmentation; Elasticsearch/Flask service. |
| **DOCOMO Digital** · *Data Scientist* *Apr 2017 - Aug 2019*<br>Unsupervised fraud detection (behaviour clustering, outlier scoring) and contribution to default-payment scoring on Scala/Spark. | **Digilant** · *Machine Learning Engineer* *Jun 2015 - Apr 2017*<br>Lead author on Shapley-value multi-touch attribution; Consumer Persona modelling on Scala/Spark, Redshift, and AWS. |
| **Engineering & Teaching** *2007 - 2021*<br>Tunnel Site Engineer, Obras Subterráneas (2007-2009): NATM rail tunnels (EUR 40-80M), site planning, drill-and-blast, crews up to 20. Teaching at IEBS School (2019-2021, Big Data/ML/AI); maths & science tutoring, London (2011-2015). | **Freelance** · *Data Scientist* *Mar 2022 - Jun 2025*<br>On-demand side projects: print-run demand forecasting for a magazine publisher (CatBoost quantile models, Beta stockout risk, SHAP, Docker), FAISS semantic search for a media platform, and Bayesian covariance / portfolio optimization research (PyMC Wishart-Bartlett) for a WealthTech firm. |

<!-- pagebreak -->

## SKILLS

| **ML & Deep Learning** | **LLMs & Agentic Systems** |
| --- | --- |
| PyTorch (transformers, embeddings, autoencoders, transfer learning), LightGBM, CatBoost, TensorFlow Ranking, Bayesian evaluation and bandits, ranking and recommender systems, forecasting, fraud and anomaly detection, active learning, NLP (sentence-transformers, BERT, FAISS) | Agent harnesses (Python REPL, AST execution graph, composable hooks), structured extraction (Pydantic), quote provenance verification, LLM-as-a-judge benchmarks, rubric-based LLM evaluation, BM25 knowledge graphs, LangGraph, MCP/CLI harnesses, golden sets, hidden-fold benchmarks, local inference (Ollama, llama.cpp, Qwen) |
| **Data & Production Systems** | **Architecture, Engineering & Delivery** |
| Python, TypeScript (frontend integration), SQL, Scala, PySpark, Databricks, Polars, Dask, ONNX train/serve parity, FastAPI, Ray Serve, PostgreSQL, Elasticsearch, Docker, MLflow, GitHub Actions, AWS (S3, EMR, Athena, SQS, DynamoDB), Azure/AKS | Problem framing, Domain-Driven Design, typed wire contracts, AST-checked ontologies, deterministic CI correctness gates, mutation testing, reproducible pipelines, code review, technical onboarding and knowledge transfer |

---

## SELECTED PROJECTS & PUBLIC WRITING

- **The Sovereign Triad (ini, phi, sah)** ([map](https://taoaieng.io/pub/infog/triad/)): Three decoupled open-source Python repos pointing outward at production ML and agentic engineering under distill-dont-link across structure ([ini](https://github.com/adrianmatias/ini)), runtime ([phi](https://github.com/adrianmatias/phi)), and judgement ([sah](https://github.com/adrianmatias/sah)).
- **phi, open-source agent harness, benchmark, and preprint** ([repo](https://github.com/adrianmatias/phi), [preprint v0.2](https://github.com/adrianmatias/phi/tree/main/paper), [essay](https://taoaieng.io/pub/essays/phi/)): 2,803-LOC Python execution kernel (pydantic + rich, zero frameworks): one recursive invoke primitive over an isolated REPL, live AST graph, symbolic error-tail guard (c17), and nine HTTP/CLI backends. Tied #1 of 5 at 5/8 on public Terminal-Bench (n=8, 0 exceptions) alongside Microsoft freehand at 16% lower cost, ahead of pi (4/8), terminus-2 (3/8), and opencode (2/8); #3 of 8 (119/160, tied #1 at 8/8 hard gates) on frozen blind repo audits (R8-J, n=8) with c17 cutting turns 45% vs baseline; preprint v0.2 (10-page PDF, LaTeX, CITATION.cff; staged for Zenodo/arXiv), refuted rollbacks (c16), and 587 runs are public.
- **sah, engineering-judgement graph (formerly wit)** ([github.com/adrianmatias/sah](https://github.com/adrianmatias/sah)): Zero-dependency Markdown and pure-stdlib BM25 claim graph (129 nodes, 378 typed edges, 65 tensions, 12 question themes, 15 graph gates, 13 code gates) queried before open-world decisions; supersedes The Mirror prototype.
- **ini, agentic engineering standard** ([github.com/adrianmatias/ini](https://github.com/adrianmatias/ini), [map](https://taoaieng.io/pub/infog/ini/)): Plain-file standard and Python CI harness distilled from opo: typed contracts, OOP boundaries, AST-rendered domain ontology, cross-family review, and 13 witness-proven deterministic gates.
- **opo, exam preparation product** ([opo.taoaieng.io](https://opo.taoaieng.io/)): Live product for three Spanish civil-service exams, built and run alone: cited legislative corpus (no RAG), diagnostic study plan, automated Stripe-to-delivery service, human-gated LangGraph item generation, and 14 CI gates.
- **pub, essays & technical maps** ([taoaieng.io/pub](https://taoaieng.io/pub/)): Self-contained technical writing and sourced maps, including *The Sovereign Triad*, *phi: One Recursive Primitive Over a Framework*, *From Ambiguity to a Trusted AI System*, *Closing Doors*, *The Next Last Bottleneck*, and *Closed AI vs. Sovereign AI*.
- **RAG Blog, tx_class & the-real-mle-challenge** ([ragblog](https://github.com/adrianmatias/ml-sandbox/tree/master/ragblog), [tx_class](https://github.com/adrianmatias/ml-sandbox/tree/master/tx_class), [mle-challenge](https://github.com/adrianmatias/the-real-mle-challenge)): Local RAG (52 posts, 904 chunks, 16 GB GPU, Ollama/Qwen3/Ragas); real-time card-fraud API (CatBoost + Isolation Forest, FastAPI, Docker, Ray Serve); production ML refactor.
- **not the tao** ([youtube.com/@notTheTaoWithAdrianMatias](https://youtube.com/@notTheTaoWithAdrianMatias)): Solo series on simplicity, ML systems, local AI, and ontology.

---

## EDUCATION & SELECTED COURSES

| | |
|---|---|
| **MSc Geological Engineering** · University of Oviedo (2010-2012) *(thesis: finite-element analysis of tunnel supports, Vega del Ciego rail tunnel)*<br>**Degree in Mining & Energy Engineering** · University of León (2012) *(final project: drill-and-blast design for the same tunnel)*<br>**BSc Mining Engineering** · University of León (2003-2007) | Claude Code: Agentic Coding (2026) · MLOps Specialization (2021) · Deep Learning Specialization (2016) · Structuring ML Projects (2018) · PyTorch Siamese Networks (2022) · Apache Spark for Scalable ML (2015) · Functional Programming in Scala (2017) · MITx Analytics Edge &amp; Python CS (2014) |

---

*References available on request*

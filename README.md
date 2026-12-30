# Mamanth Kondapalli

**Forward Deployed Engineer | Agentic AI, RAG & Enterprise Integrations | Cincinnati, Ohio**

I take machine learning, RAG, and tool-using agents from prototype to production. I work directly with customer teams to scope problems, define success metrics, connect AI to existing business systems, and own deployment, scaling, and monitoring on AWS and GCP.

[Explore my portfolio](https://mamanthkondapalli.github.io/)

## Selected projects

- [RAG Release Gate](https://github.com/Mamanthkondapalli/rag-release-gate) — Offline Python CI gate for retrieval, citation, and abstention regressions, with synthetic document-access policy checks and opt-in query-level audit. [Passing CI](https://github.com/Mamanthkondapalli/rag-release-gate/actions/runs/51813944348) · [Release Lab](https://mamanthkondapalli.github.io/#release-lab).
- [RAG Document Chatbot](https://github.com/Mamanthkondapalli/rag-document-chatbot) — PDF/text QA with LangChain, ChromaDB, GPT-4o-mini, and FastAPI. Quote validation and abstention; [stable ingestion IDs](https://github.com/Mamanthkondapalli/rag-document-chatbot#repeatable-ingestion-and-stable-evaluation-ids) avoid unchanged reingestion duplicates (synthetic embeddings); [content-free query diagnostics](https://github.com/Mamanthkondapalli/rag-document-chatbot#opt-in-query-diagnostics-content-free-jsonl). [Offline scoped support-tool demo](https://github.com/Mamanthkondapalli/rag-document-chatbot#scoped-support-tool-demo-offline) includes [approval expiry and revocation](https://github.com/Mamanthkondapalli/rag-document-chatbot#time-bounded-and-revocable-approval-grants) and [local SQLite receipt recovery](https://github.com/Mamanthkondapalli/rag-document-chatbot#local-durable-mock-and-lost-acknowledgement): stale grants block first writes, while authorized exact retries reconcile committed receipts. [Ticket revision guard](https://github.com/Mamanthkondapalli/rag-document-chatbot#ticket-revision-guard-for-reviewed-answers) requires fresh retrieval/review after an edit; a committed historical receipt still reconciles for authorized exact retries. [Passing CI](https://github.com/Mamanthkondapalli/rag-document-chatbot/actions/runs/52774494949).
- [Skin Analysis App](https://github.com/Mamanthkondapalli/skin-analysis-app) — Expo portfolio prototype with TypeScript on-device vision and traceable rules-based recommendations. 61 unit tests; [camera-free sample](https://github.com/Mamanthkondapalli/skin-analysis-app#browser-demo-local-no-account-or-camera) and [preview recovery](https://github.com/Mamanthkondapalli/skin-analysis-app#camera-preview-readiness-and-recovery) verified in desktop and narrow browser tests with synthetic media. [Actual browser shutter / JPEG quality gate](https://github.com/Mamanthkondapalli/skin-analysis-app#browser-shutter-and-jpeg-format-contract) rejects dark and bright streams without scores and accepts a geometric texture. [Capture deadline and safe retry](https://github.com/Mamanthkondapalli/skin-analysis-app#bounded-shutter-response-and-safe-retry) verified in separate held-response desktop/narrow browser fault tests: timeout without scores, wait rather than overlap, and ignore late results. Not native-camera, real-face or medical validation. [Passing CI](https://github.com/Mamanthkondapalli/skin-analysis-app/actions/runs/52818273460).
- [Inventory Forecasting and Optimization](https://github.com/Mamanthkondapalli/inventory-forecasting-optimization) — Python/SQL, Prophet, and Streamlit. Read-only preflight blocks missing dates and invalid inputs; optional `--as-of` also rejects uniformly stale or future sales before fitting or writes. 34 tests and three synthetic CI quality reports; blocked runs preserve prior forecasts. [Quality gate](https://github.com/Mamanthkondapalli/inventory-forecasting-optimization#sales-quality-gate) · [Passing CI](https://github.com/Mamanthkondapalli/inventory-forecasting-optimization/actions/runs/51975203887).

**Additional project:** [Predictive Healthcare Analytics](https://github.com/Mamanthkondapalli/healthcare-risk-platform) — Flask ML prototype with [structural serving-artifact checks](https://github.com/Mamanthkondapalli/healthcare-risk-platform#serving-artifact-readiness) and a [trusted local release manifest](https://github.com/Mamanthkondapalli/healthcare-risk-platform#model-release-identity-and-compatibility). [Persisted prediction release IDs](https://github.com/Mamanthkondapalli/healthcare-risk-platform#persisted-prediction-release-provenance) preserve older release IDs and unknown legacy rows; invalid bundles trigger 503 without new predictions. [Offline feature drift](https://github.com/Mamanthkondapalli/healthcare-risk-platform#offline-synthetic-feature-drift-diagnostics) compares independent synthetic windows against fixed training-only bins: 13 stable, seven alerts or 13 insufficient, with null PSI for the small window. 161 tests including synthetic training and inference; not live monitoring or clinical validation. [Passing CI](https://github.com/Mamanthkondapalli/healthcare-risk-platform/actions/runs/52815642151).

## Experience

**Forward Deployed Engineer, Scale AI** · September 2025–Present · USA  
Customer-facing engineering across five enterprise deployments, including RAG over knowledge bases of 100,000+ documents and a LangGraph support-triage workflow integrated with Salesforce and ServiceNow. The workflow cut median ticket handling time by about 35% in the first two months after rollout. On one deployment, prompt caching and model routing reduced monthly LLM token spend by about 40%, with answer quality held steady in regression evaluations. I also build integrations, secure APIs, and customer demos, and monitor models in production.

**AI Engineer, Kanerika** · February 2022–June 2024 · India  
Client-facing predictive modeling and data engineering with Python, TensorFlow, PyTorch, scikit-learn, Spark, and Kafka. Served models using FastAPI and supported releases with MLflow, Docker, SageMaker, and CI/CD.

## Technical focus

- **Languages & product:** Python, TypeScript, JavaScript, Go, SQL, React, Next.js, Node.js
- **Agents & RAG:** OpenAI and Claude APIs, LangChain, LangGraph, LlamaIndex, MCP, Milvus, Pinecone, pgvector, RAGAS, LangSmith
- **Integrations & security:** FastAPI, REST, gRPC, Kafka, Redis, PostgreSQL, Salesforce and ServiceNow APIs, Slack, OAuth/SSO, RBAC, tenant isolation
- **ML & deployment:** PyTorch, TensorFlow, scikit-learn, vLLM, Ray Serve, AWS, GCP, Docker, Kubernetes, Terraform, CI/CD, MLflow, Prometheus, Grafana

## Education

- MEng in Computer Science — University of Cincinnati, May 2026
- BTech in Computer Science — CVR College of Engineering, May 2024

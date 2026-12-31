# Mamanth Kondapalli

**Forward Deployed Engineer | Agentic AI, RAG & Enterprise Integrations | Cincinnati, Ohio**

I take machine learning, RAG, and tool-using agents from prototype to production. I work directly with customer teams to scope problems, define success metrics, connect AI to existing business systems, and own deployment, scaling, and monitoring on AWS and GCP.

[Explore my portfolio](https://mamanthkondapalli.github.io/)

## Selected projects

- [RAG Release Gate](https://github.com/Mamanthkondapalli/rag-release-gate) — Offline Python CI gate for retrieval, citation, and abstention regressions, with synthetic document-access policy checks and opt-in query-level audit. [Passing CI](https://github.com/Mamanthkondapalli/rag-release-gate/actions/runs/51813944348) · [Release Lab](https://mamanthkondapalli.github.io/#release-lab).
- [RAG Document Chatbot](https://github.com/Mamanthkondapalli/rag-document-chatbot) — LangChain, ChromaDB, GPT-4o-mini and FastAPI for grounded PDF/text QA. Stable ingestion IDs, citation validation, content-free traces. In the [offline support-tool demo](https://github.com/Mamanthkondapalli/rag-document-chatbot#scoped-support-tool-demo-offline), revision-bound approvals and exact receipt replay guard writes; [bounded read retries](https://github.com/Mamanthkondapalli/rag-document-chatbot#bounded-read-only-retry-budget) never retry generation or auto-write. [Passing CI](https://github.com/Mamanthkondapalli/rag-document-chatbot/actions/runs/52980667108) · [Replay cases](https://mamanthkondapalli.github.io/#project-rag).
- [Skin Analysis App](https://github.com/Mamanthkondapalli/skin-analysis-app) — Expo/TypeScript on-device vision prototype, quality rejection and traceable rules. Actual synthetic-media browser shutter/JPEG and [foreground interruption](https://github.com/Mamanthkondapalli/skin-analysis-app#foreground-only-camera-scan-lifecycle) tests cover safe retry, no stale results and no automatic reopen; not hardware cancellation, real-face or medical validation. [61-test and browser CI](https://github.com/Mamanthkondapalli/skin-analysis-app/actions/runs/53027543496) · [Quality demo](https://mamanthkondapalli.github.io/#project-skin).
- [Inventory Forecasting and Optimization](https://github.com/Mamanthkondapalli/inventory-forecasting-optimization) — Python/SQL, Prophet, and Streamlit. Read-only preflight blocks missing dates and invalid inputs; optional `--as-of` also rejects uniformly stale or future sales before fitting or writes. 34 tests and three synthetic CI quality reports; blocked runs preserve prior forecasts. [Quality gate](https://github.com/Mamanthkondapalli/inventory-forecasting-optimization#sales-quality-gate) · [Passing CI](https://github.com/Mamanthkondapalli/inventory-forecasting-optimization/actions/runs/51975203887).

**Additional project:** [Predictive Healthcare Analytics](https://github.com/Mamanthkondapalli/healthcare-risk-platform) — Flask ML prototype with verified local serving bundles and persisted prediction release IDs. [Training-only drift checks](https://github.com/Mamanthkondapalli/healthcare-risk-platform#offline-synthetic-feature-drift-diagnostics) and a [paired release gate](https://github.com/Mamanthkondapalli/healthcare-risk-platform#offline-synthetic-model-release-gate) compare synthetic model versions under one threshold, blocking regressions even if recall rises. [182-test CI](https://github.com/Mamanthkondapalli/healthcare-risk-platform/actions/runs/53006118723) · [Evaluation demos](https://mamanthkondapalli.github.io/#project-health). Offline engineering evidence, not clinical validation.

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

# Mamanth Kondapalli

**Forward Deployed Engineer | Agentic AI, RAG & Enterprise Integrations | Cincinnati, Ohio**

I take machine learning, RAG, and tool-using agents from prototype to production. I work directly with customer teams to scope problems, define success metrics, connect AI to existing business systems, and own deployment, scaling, and monitoring on AWS and GCP.

[Explore my portfolio](https://mamanthkondapalli.github.io/)

## Selected projects

- [RAG Release Gate](https://github.com/Mamanthkondapalli/rag-release-gate) — Offline Python CI gate for retrieval, citation, and abstention regressions, with synthetic document-access policy checks and opt-in query-level audit. [Passing CI](https://github.com/Mamanthkondapalli/rag-release-gate/actions/runs/51813944348) · [Release Lab](https://mamanthkondapalli.github.io/#release-lab).
- [RAG Document Chatbot](https://github.com/Mamanthkondapalli/rag-document-chatbot) — PDF/text QA with LangChain, ChromaDB, GPT-4o-mini, and FastAPI. Quote validation and abstention; [stable ingestion IDs](https://github.com/Mamanthkondapalli/rag-document-chatbot#repeatable-ingestion-and-stable-evaluation-ids) avoid unchanged reingestion duplicates (synthetic embeddings); [content-free query diagnostics](https://github.com/Mamanthkondapalli/rag-document-chatbot#opt-in-query-diagnostics-content-free-jsonl). [Offline scoped support-tool demo](https://github.com/Mamanthkondapalli/rag-document-chatbot#scoped-support-tool-demo-offline) includes optional [local SQLite receipt recovery](https://github.com/Mamanthkondapalli/rag-document-chatbot#local-durable-mock-and-lost-acknowledgement): one mock attachment after a lost acknowledgement and authorized retry. [Passing CI](https://github.com/Mamanthkondapalli/rag-document-chatbot/actions/runs/52316014446).
- [Skin Analysis App](https://github.com/Mamanthkondapalli/skin-analysis-app) — Expo portfolio prototype with TypeScript on-device vision and traceable rules-based recommendations. 61 unit tests; [camera-free sample](https://github.com/Mamanthkondapalli/skin-analysis-app#browser-demo-local-no-account-or-camera) and [preview recovery](https://github.com/Mamanthkondapalli/skin-analysis-app#camera-preview-readiness-and-recovery) verified in desktop and narrow browser tests with synthetic media, including retry after startup failure. A 12-second startup deadline also passed. Not native-camera or medical validation. [Passing CI](https://github.com/Mamanthkondapalli/skin-analysis-app/actions/runs/52364509255).
- [Inventory Forecasting and Optimization](https://github.com/Mamanthkondapalli/inventory-forecasting-optimization) — Python/SQL, Prophet, and Streamlit. Read-only preflight blocks missing dates and invalid inputs; optional `--as-of` also rejects uniformly stale or future sales before fitting or writes. 34 tests and three synthetic CI quality reports; blocked runs preserve prior forecasts. [Quality gate](https://github.com/Mamanthkondapalli/inventory-forecasting-optimization#sales-quality-gate) · [Passing CI](https://github.com/Mamanthkondapalli/inventory-forecasting-optimization/actions/runs/51975203887).

**Additional project:** [Predictive Healthcare Analytics](https://github.com/Mamanthkondapalli/healthcare-risk-platform) — Flask ML prototype with [structural serving-artifact checks](https://github.com/Mamanthkondapalli/healthcare-risk-platform#serving-artifact-readiness) and a [trusted local release manifest](https://github.com/Mamanthkondapalli/healthcare-risk-platform#model-release-identity-and-compatibility). A same-length metrics change that passes structural checks triggers 503 without new prediction rows. 126 tests including synthetic training and inference; not clinical validation. [Passing CI](https://github.com/Mamanthkondapalli/healthcare-risk-platform/actions/runs/52342891522).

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

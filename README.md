# Hi, I'm Rajvardhan Singh

### AI Engineer | Agents | LLM Reliability | Computer Vision

I build **agents, vision pipelines and ML models, then make sure they hold up.**

[![Portfolio](https://img.shields.io/badge/Portfolio-000000?logo=vercel&logoColor=white)](https://rajvardhansingh.vercel.app/)
[![Resume](https://img.shields.io/badge/Resume-PDF-red)](https://rajvardhansingh.vercel.app/Rajvardhan-Singh-Resume.pdf)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/rajvardhan-singh-01806a316/)
[![Email](https://img.shields.io/badge/Email-D14836?logo=gmail&logoColor=white)](mailto:singh.rajvardhan.it@gmail.com)

---

## Live Projects

| Project | What it does | Live | Code |
|---|---|---|---|
| **DriftWatch** | Quality-drift monitor for production LLM apps. Combines five signals (embedding drift, self-consistency, canary probes, judge trend, hallucination risk) into one drift score. | [Live](https://drift-watch-rouge.vercel.app) · [PyPI](https://pypi.org/project/driftwatch-llm/) | [Repo](https://github.com/Rajvardhansingh1/DriftWatch) |
| **SentinelAI** | Guardrail and evaluation proxy for LLM calls: injection, jailbreak, PII and secret screening, schema validation, grounding scores, agent red-teaming. | [Live](https://sentinelai-fraud-copilot-project.vercel.app) | [Repo](https://github.com/Rajvardhansingh1/SentinelaiFraudCopilotProject) |
| **SpecTrace** | Change-impact analysis for OpenAPI specs and Markdown docs, backed by a dependency graph with an optional LLM summary layer. | [Live](https://spec-trace-eight.vercel.app) | [Repo](https://github.com/Rajvardhansingh1/SpecTrace) |
| **RecoveryOS** | Release-prep agent built to survive crashes, timeouts and bad model replies. | [Live](https://recovery-os-alpha-three.vercel.app) | [Repo](https://github.com/Rajvardhansingh1/RecoveryOS) |
| **Cold Storage ERP** | ERP app for cold storage operations. | [Live](https://cold-storage-erp.vercel.app) | [Repo](https://github.com/Rajvardhansingh1/cold-storage-erp) |
| **Portfolio** | Static Next.js portfolio with write-ups for every project. | [Visit](https://rajvardhansingh.vercel.app/) | n/a |

---

## Featured Projects

### RecoveryOS: a release agent that survives failure

**Python · LLM agents · Postgres (Neon) · Checkpointed runs**

Inspects a repo, runs checks, writes a changelog, picks a version and builds a release plan. If the model fails, deterministic code takes over; if the process crashes, it resumes from the last checkpoint without repeating a side effect. Publishing needs an approval that is re-checked at publish time.

| Metric | RecoveryOS | Baseline |
|---|---|---|
| Recovery across 61 fault scenarios | **100%** | 72.6% |
| Duplicate side effects | **0** | 21 |
| Approval bypasses | **0** | 4 |

[Live](https://recovery-os-alpha-three.vercel.app) · [Repo](https://github.com/Rajvardhansingh1/RecoveryOS) · [How it works](https://rajvardhansingh.vercel.app/projects/recoveryos)

---

### DriftWatch: drift monitoring for LLM apps

Observe-only monitor that turns five signals into a single drift score. Published on PyPI as `driftwatch-llm`.

[Live](https://drift-watch-rouge.vercel.app) · [Repo](https://github.com/Rajvardhansingh1/DriftWatch) · [PyPI](https://pypi.org/project/driftwatch-llm/) · [How it works](https://rajvardhansingh.vercel.app/projects/driftwatch)

---

### SentinelAI: guardrails and evals for LLM calls

Screens for prompt injection, jailbreaks, PII and secrets (Presidio plus regex), validates schemas, scores grounding, and red-teams agents.

[Live](https://sentinelai-fraud-copilot-project.vercel.app) · [Repo](https://github.com/Rajvardhansingh1/SentinelaiFraudCopilotProject) · [How it works](https://rajvardhansingh.vercel.app/projects/sentinelai)

---

### SpecTrace: API change-impact analysis

Finds everything that quietly stopped being true after an API change, with the exact source line proving each dependency. Facts come from the graph, never the model.

[Live](https://spec-trace-eight.vercel.app) · [Repo](https://github.com/Rajvardhansingh1/SpecTrace) · [How it works](https://rajvardhansingh.vercel.app/projects/spectrace)

---

## More Projects

| Project | Stack | Link |
|---|---|---|
| AI Career Mentor: resume to roadmap, courses and job plan via a 4-tool LangChain agent | Streamlit, LangChain, spaCy, Cohere, Together AI | [Repo](https://github.com/Rajvardhansingh1/ai-career-mentor) |
| Fake Job Prediction: fraud detection on 17,880 postings | Python, scikit-learn, XGBoost, TF-IDF | [Repo](https://github.com/Rajvardhansingh1/Fake-Job-Prediction) |
| Object Detection and Handwriting Extraction | FastAPI, YOLOv8, PaddleOCR, Flutter | [Repo](https://github.com/Rajvardhansingh1/objectdetectionhandwritingclassification) |
| Face Recognition Model | OpenCV, dlib, MySQL, tkinter | [Repo](https://github.com/Rajvardhansingh1/FACERECOG_PROGRAMS) |
| Handwriting Classifier: 99.2% accuracy CNN | TensorFlow, Python | [Write-up](https://rajvardhansingh.vercel.app/projects/handwriting-classifier) |
| Smart Document Verification using quantum cryptography | Python | [Repo](https://github.com/Rajvardhansingh1/SmartDocumentVerficationusingQuantumCryptography) |

---

## Experience

- **Management Trainee, Deloitte** (Jul 2026 to present), placed with MBRDI. Built an agentic n8n workflow that maintains project knowledge bases from chat, and a PaddleOCR / RapidOCR pipeline that extracts reimbursement fields from receipts. Won the company-wide hackathon with "True Cost Chatbot".
- **Virtual Intern, Deloitte** (Jan to Jun 2026). Co-built a three-agent LangGraph platform that generates market-analysis PPTX reports.
- **Data Analyst Intern, VDT Pipeline Integrity Solutions** (Jun to Jul 2025). Raised pipeline-defect measurement accuracy from 50% to 90%.
- **Research Intern, Dr. Bhim Rao Ambedkar University** (May to Jul 2024). Built a TensorFlow CNN handwriting classifier at 99.2% accuracy.

---

## Recently Pushed Repos

<!-- RECENT-REPOS:START -->
| Repo | Description | Language | Last push |
|---|---|---|---|
| [SentinelaiFraudCopilotProject](https://github.com/Rajvardhansingh1/SentinelaiFraudCopilotProject) |  | Python | 2026-12-06 |
| [VoiceAgenticTool](https://github.com/Rajvardhansingh1/VoiceAgenticTool) |  | Python | 2026-11-29 |
| [RecoveryOS](https://github.com/Rajvardhansingh1/RecoveryOS) |  | Python | 2026-10-25 |
| [SpecTrace](https://github.com/Rajvardhansingh1/SpecTrace) |  | Python | 2026-10-19 |
| [DriftWatch](https://github.com/Rajvardhansingh1/DriftWatch) |  | Python | 2026-10-14 |
<!-- RECENT-REPOS:END -->

*This list updates itself daily via GitHub Actions.*

---

## Technical Skills

**Agents and LLM apps:** LangGraph, LangChain, n8n, Groq, RAG (BM25 + vector), guardrails and evals, LLM observability

![LangChain](https://img.shields.io/badge/LangChain-121212?logo=langchain&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-4B0082)
![n8n](https://img.shields.io/badge/n8n-EA4B71?logo=n8n&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-F55036)

**Machine learning and vision:**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?logo=tensorflow&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?logo=pytorch&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-189AB4)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?logo=opencv&logoColor=white)
![YOLOv8](https://img.shields.io/badge/YOLOv8-00FFFF?logoColor=black)
![PaddleOCR](https://img.shields.io/badge/PaddleOCR-0053D6)

**Data:**

![SQL](https://img.shields.io/badge/SQL-003B57?logo=databricks&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?logo=powerbi&logoColor=black)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-005C84?logo=mysql&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)
![Supabase](https://img.shields.io/badge/Supabase-3ECF8E?logo=supabase&logoColor=white)

**Backend and delivery:**

![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Next.js](https://img.shields.io/badge/Next.js-000000?logo=nextdotjs&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?logo=typescript&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Flutter](https://img.shields.io/badge/Flutter-02569B?logo=flutter&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?logo=githubactions&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-2EAD33?logo=playwright&logoColor=white)
![C++](https://img.shields.io/badge/C%2B%2B-00599C?logo=cplusplus&logoColor=white)

---

## Certifications

- [NLP on Google Cloud](https://coursera.org/share/399d3a936144b23a1b4f0627bc6a8c8c) (Coursera)
- [Supervised ML: Regression](https://coursera.org/share/3861e3c2747e954c22e7fd2dc55f769f) (Coursera)
- [Supervised ML: Classification](https://coursera.org/share/9884f301e841821a9baa44629598eaf5) (Coursera)

## Leadership

- Won Deloitte's company-wide hackathon, "True Cost Chatbot" (2026)
- Managed 4 college fests with 500+ participants each
- Management Head, Ada Dramatics
- AI-ML Sub-Head, GDSC

---

## GitHub Activity

<div align="center">

<img src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=Rajvardhansingh1&theme=github_dark" />
<br/>
<img src="https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=Rajvardhansingh1&theme=github_dark" />
<img src="https://github-profile-summary-cards.vercel.app/api/cards/most-commit-language?username=Rajvardhansingh1&theme=github_dark" />
<br/>
<img src="https://github-profile-summary-cards.vercel.app/api/cards/stats?username=Rajvardhansingh1&theme=github_dark" />
<img src="https://github-profile-summary-cards.vercel.app/api/cards/productive-time?username=Rajvardhansingh1&theme=github_dark&utcOffset=5.5" />

</div>

---

### Building AI systems that hold up.

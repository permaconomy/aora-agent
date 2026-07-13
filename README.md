<p align="center">
  <img src="public/nativelyai.svg" alt="AORA" width="120" />
</p>

<h1 align="center">AORA</h1>

<p align="center">
  <strong>Adaptive & Optimized Routing Agent</strong><br>
  <em>Intelligently routes every AI inference to the optimal model — balancing quality, speed, and cost.</em>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/status-live-brightgreen?style=flat-square" alt="Status" />
  <img src="https://img.shields.io/badge/python-3.12-blue?style=flat-square" alt="Python" />
  <img src="https://img.shields.io/badge/react-19-4F8CFF?style=flat-square" alt="React" />
  <img src="https://img.shields.io/badge/docker-ready-2496ED?style=flat-square" alt="Docker" />
  <img src="https://img.shields.io/badge/Fireworks%20AI-Track%201-F28D35?style=flat-square" alt="Fireworks AI Track 1" />
</p>

---

## Overview

AORA is an **adaptive AI routing agent** purpose-built for the [Fireworks AI Track 1 competition](https://fireworks.ai). Instead of hardcoding a single model for every task, AORA analyzes each incoming request across **8 capability categories** and dynamically selects the most suitable model using a configurable multi-factor utility score.

The system is composed of three integrated layers:

| Layer | Tech | Role |
|-------|------|------|
| **AORA Dashboard** | React 19 + TypeScript + Tailwind CSS | UI for monitoring, configuration, and interactive testing |
| **AORA Core** | Python 3.12 + FastAPI + httpx | Intelligent routing engine + Fireworks API client |
| **Telemetry** | Supabase | Persistent store for routing decisions, latency, and model performance |

---

## How It Works

AORA routes every inference request through a 4-step pipeline:

1. **Profile** — The Task Profiler analyzes the prompt to determine its category (factual knowledge, math reasoning, code generation, sentiment, summarization, NER, logic, code debug) and complexity level.

2. **Score** — The Capability Registry maintains quality estimates for every available model across all 8 categories, using a fallback chain: benchmark data → heuristic → safe defaults.

3. **Optimize** — The Utility Engine scores each candidate model using three configurable weights:
   - **Quality** — How well the model fits the detected task type
   - **Latency** — How fast the model responds
   - **Cost** — Token efficiency

4. **Select** — The highest-scoring model is chosen, the inference is executed via Fireworks, and the full decision (model, rationale, latency, confidence) is logged to Supabase.

---

## Features

### Dashboard (React)

| Page | Description |
|------|-------------|
| **Overview** | Live stat cards — total tasks, average latency, tokens saved, model distribution chart |
| **Tasks** | Browse all routing decisions with search, filter by category, and detail view |
| **Models** | View discovered models with their capability scores across all 8 categories |
| **Configuration** | Adjust utility weight sliders (quality vs. latency vs. cost) and toggle models on/off |
| **Telemetry** | Sortable table of all routing records with export to CSV |
| **API Playground** | Send live inference requests to AORA Core and inspect the full routing decision |

### AORA Core (Python/FastAPI)

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/health` | GET | Health check — returns status and uptime |
| `/models` | GET | List discovered models with capability profiles |
| `/infer` | POST | Single inference — accepts prompt + optional category hint |
| `/batch` | POST | Batch inference — reads `/input/tasks.json`, writes `/output/results.json` (competition mode) |

### Competition Ready

- ✅ Reads tasks from `/input/tasks.json`
- ✅ Routes through `FIREWORKS_BASE_URL` only
- ✅ Respects `ALLOWED_MODELS` — never hardcodes model IDs
- ✅ Writes results to `/output/results.json`
- ✅ Containerized for `linux/amd64` — 4GB RAM, 2 vCPU, 10 min runtime
- ✅ Meets all Track 1 constraints

---

## Quick Start

### Prerequisites

- Node.js 20+
- Python 3.12+
- Docker
- A Fireworks AI API key
- Supabase project (optional — for telemetry persistence)

### Running the Dashboard

```bash
npm install
npm run dev

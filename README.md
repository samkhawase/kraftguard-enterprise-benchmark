# KraftGuard Enterprise 50-Repo Benchmark

A publicly auditable 50-project enterprise AI discovery and governance benchmark for **KraftGuard** (`kraftguard-scan`).

## Purpose

Enterprise AI governance requires accurate, zero-blind-spot discovery across heterogeneous codebases—without flooding security teams with false positives on standard non-AI services. This benchmark corpus models a realistic 50-repository enterprise portfolio:

- **10 AI Consumer & Platform Apps (`ai-01-*` – `ai-10-*`)**: Covering standard SDKs plus 6 critical blind spots commonly missed by traditional SBOM/SCA tools such as `cdxgen`.
- **36 Non-AI Control Apps (`nonai-01-*` – `nonai-36-*`)**: Representative web, API, CLI, and infrastructure services expected to produce **0% false positives**.
- **2 Heavy OSS AI Monorepos (`oss-01-litellm`, `oss-02-vercel-ai`)**: Large-scale real-world AI frameworks for throughput and scale testing.
- **2 Adversarial Repos (`adv-01-*`, `adv-02-*`)**: Edge-case and evasion/noise tests.

## AI Apps & `cdxgen` Blind Spots

| App Directory | What It Tests | `cdxgen` Blind Spot? |
| :--- | :--- | :---: |
| `ai-01-python-rag` | Python RAG service using OpenAI / LangChain / vector store SDKs | No |
| `ai-02-java-invoice` | Java Spring Boot service with AI SDK dependencies | No |
| `ai-03-go-triager` | Go service calling LLM APIs | No |
| `ai-04-ts-copilot` | TypeScript copilot / agent application | No |
| `ai-05-mcp-server` | Model Context Protocol (MCP) server configuration & tool definitions | **Yes** |
| `ai-06-tf-bedrock-vertex` | Terraform IaC provisioning AWS Bedrock & GCP Vertex AI | **Yes** |
| `ai-07-k8s-vllm-cronjob` | Kubernetes manifests deploying vLLM inference workloads | **Yes** |
| `ai-08-ollama-modelfile` | Local LLM `Modelfile` / Ollama model definitions | **Yes** |
| `ai-09-leaked-secret` | Hardcoded AI provider API key in source/config | **Yes** |
| `ai-10-research-assistant-api` | Direct HTTP/REST LLM API calls without official SDK packages | **Yes** |

## Non-AI Control Apps (`nonai-01-*` – `nonai-36-*`)

The 36 control repositories span Python (Flask), Go (Gin), Node.js (Express), and standard enterprise microservices with zero AI dependencies, models, IaC AI resources, or AI secrets. Expected detection rate: **0% false positives**.

## Independent Verification

Run `kraftguard-scan` against the cloned repository (or individual subdirectories) to reproduce discovery and governance findings:

```bash
git clone https://github.com/samkhawase/kraftguard-enterprise-benchmark.git
cd kraftguard-enterprise-benchmark

# Scan the entire 50-project corpus
kraftguard-scan .

# Or scan an individual project
kraftguard-scan ./ai-05-mcp-server
```

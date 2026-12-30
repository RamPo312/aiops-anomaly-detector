<div align="center">

# AIOps Anomaly Detector
### MLOps model serving on Amazon EKS — Terraform · Helm · ArgoCD · GitHub Actions · Prometheus

[![CI](https://github.com/RamPo312/aiops-anomaly-detector/actions/workflows/ci-cd.yaml/badge.svg)](https://github.com/RamPo312/aiops-anomaly-detector/actions)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-EKS-326CE5?logo=kubernetes&logoColor=white)
![Terraform](https://img.shields.io/badge/Terraform-7B42BC?logo=terraform&logoColor=white)
![ArgoCD](https://img.shields.io/badge/GitOps-ArgoCD-EF7B4D?logo=argo&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

**By [Ram Polarapu](https://rampo312.github.io/portfolio/)** — Platform / DevOps / Kubernetes / SRE / AI Infrastructure Engineer
[Portfolio](https://rampo312.github.io/portfolio/) · [LinkedIn](https://www.linkedin.com/in/ram-polarapu-034435246/) · [GitHub](https://github.com/RamPo312)

</div>

> A production-style AIOps/MLOps project: a FastAPI anomaly-detection service that scores infrastructure metrics (CPU, memory, latency, error rate) against a learned baseline, deployed to Amazon EKS with full IaC, GitOps, CI/CD and observability. Lightweight by design — statistical z-score scoring, no GPU required, ready to swap in IsolationForest / a trained model.

## Architecture

```mermaid
flowchart LR
  Dev[Developer] -->|git push| GH[GitHub Actions<br/>test · build · scan]
  GH --> ECR[(Amazon ECR)]
  GH -->|helm upgrade| EKS[Amazon EKS]
  Argo[ArgoCD GitOps<br/>self-heal · prune] --> EKS
  subgraph EKS Cluster
    LB[LoadBalancer] --> Pod1[FastAPI Pod]
    LB --> Pod2[FastAPI Pod]
    HPA[HPA cpu 70%] -.scales.-> Pod1
  end
  Pod1 -->|/metrics| Prom[Prometheus] --> Graf[Grafana Dashboard]
  TF[Terraform modules] --> VPC[VPC multi-AZ] & EKS & ECR
```

## Features
- **Model serving API** — `POST /predict`, `GET /health`, `GET /metrics` (Prometheus exposition format)
- **Anomaly scoring** — per-metric z-scores, severity + recommendation in response
- **Infrastructure as Code** — modular Terraform: VPC (public/private, NAT), EKS managed node group, ECR with scan-on-push; S3 remote-state backend ready to enable
- **Kubernetes production basics** — Helm chart + raw manifests, HPA, PodDisruptionBudget, NetworkPolicy, ServiceAccount, probes, resource limits, non-root
- **GitOps** — ArgoCD Application with automated sync, prune and self-heal
- **CI/CD** — GitHub Actions: pytest → Docker build → ECR push (OIDC, no static keys) → Helm deploy
- **Observability** — Prometheus scrape annotations, Grafana dashboard JSON, alert rules

## Screenshots
<!-- Add after first deploy: Grafana dashboard, ArgoCD app view, kubectl get pods/hpa -->
| Grafana | ArgoCD | API |
|---|---|---|
| _coming soon_ | _coming soon_ | _coming soon_ |

## Quickstart (local, no AWS cost)
```bash
git clone https://github.com/RamPo312/aiops-anomaly-detector.git
cd aiops-anomaly-detector
pip install -r requirements-dev.txt
pytest -q
uvicorn app.main:app --reload
curl localhost:8000/health
curl -X POST localhost:8000/predict -H 'Content-Type: application/json' \
  -d '{"cpu":98,"memory":95,"latency_ms":2500,"error_rate":25}'
# {"anomaly":true,"score":...,"severity":"critical",...}
docker build -t aiops-anomaly-detector . && docker run -p 8000:8000 aiops-anomaly-detector
```

## Deploy to EKS (guide — not executed in this repo)
> **Cost warning:** EKS control plane (~$73/mo) + worker nodes + NAT Gateway + LoadBalancer incur AWS charges. Destroy when done.
```bash
cd terraform && terraform init && terraform apply
aws eks update-kubeconfig --region us-east-1 --name aiops-anomaly-detector
helm upgrade --install aiops-anomaly-detector ../helm/aiops-anomaly-detector \
  -n aiops --create-namespace --set image.repository=<ECR_URL> --set image.tag=latest
kubectl -n aiops get svc,pods,hpa
# GitOps alternative: kubectl apply -f ../argocd/application.yaml
```
**Destroy / stop costs:** `helm uninstall aiops-anomaly-detector -n aiops && cd terraform && terraform destroy`

## Repository structure
```
app/            FastAPI service        tests/          pytest suite
terraform/      VPC · EKS · ECR modules k8s/            raw manifests
helm/           Helm chart             argocd/         GitOps Application
.github/        CI/CD workflow         monitoring/     Grafana + alerts
IDEAS.md        roadmap projects
```

## Roadmap
- [ ] IsolationForest / trained model + model versioning (MLflow)
- [ ] Drift detection and retraining pipeline
- [ ] Slack/PagerDuty alert routing from anomaly events
- [ ] More projects: see [IDEAS.md](IDEAS.md) — LLM inference gateway on GPU EKS, Backstage IDP golden paths, FinOps cost anomaly platform

## License
MIT

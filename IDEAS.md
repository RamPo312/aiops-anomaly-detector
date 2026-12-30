# Roadmap — Future Platform / AIOps Projects

Planned next projects by Ram Polarapu (roadmap, not yet built):

## 1. LLM Inference Gateway on GPU EKS
OpenAI-compatible gateway routing to vLLM/Triton model servers on GPU node groups (NVIDIA device plugin, DCGM metrics), Karpenter GPU autoscaling, token-rate limiting, prompt/response observability, blue-green model rollout with Argo Rollouts.

## 2. Backstage Internal Developer Platform — Golden Paths
Backstage + Scaffolder templates for "new microservice on EKS" (repo, CI/CD, Helm, ArgoCD app, dashboards) in one click; TechDocs, software catalog, Kubernetes plugin, cost/ownership scorecards.

## 3. FinOps Cost Anomaly Platform
AWS Cost Explorer / CUR ingestion, anomaly detection on spend by account/service/tag, Slack alerts, rightsizing recommendations, showback dashboards in Grafana.

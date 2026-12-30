"""AIOps anomaly detector: pure-python scoring, no heavy ML deps."""
import math,time,statistics
from collections import deque
from fastapi import FastAPI
from pydantic import BaseModel,Field
from fastapi.responses import PlainTextResponse
app=FastAPI(title="AIOps Anomaly Detector",version="1.0.0")
START=time.time(); REQ={"total":0,"anomalies":0}; HIST=deque(maxlen=500)
# Baseline learned from normal infra metrics: cpu%, mem%, latency_ms, error_rate
BASE={"cpu":[35,40,38,42,36,39,41],"memory":[55,57,56,58,54,56,57],"latency_ms":[120,130,125,118,122,128,124],"error_rate":[0.2,0.3,0.2,0.4,0.2,0.3,0.2]}
STATS={k:(statistics.mean(v),statistics.pstdev(v) or 1) for k,v in BASE.items()}
class Metrics(BaseModel):
 cpu:float=Field(...,ge=0,le=100); memory:float=Field(...,ge=0,le=100); latency_ms:float=Field(...,ge=0); error_rate:float=Field(...,ge=0,le=100)
def score(m:Metrics):
 zs={k:abs(getattr(m,k)-mu)/sd for k,(mu,sd) in STATS.items()}
 s=math.sqrt(sum(z*z for z in zs.values())/len(zs))
 return round(s,3),{k:round(v,2) for k,v in zs.items()}
@app.get("/health")
def health(): return {"status":"ok","uptime_s":round(time.time()-START,1)}
@app.post("/predict")
def predict(m:Metrics):
 REQ["total"]+=1; s,zs=score(m); anomaly=s>3.0
 if anomaly: REQ["anomalies"]+=1
 HIST.append(s)
 return {"anomaly":anomaly,"score":s,"threshold":3.0,"z_scores":zs,"severity":"critical" if s>6 else "warning" if anomaly else "normal","recommendation":"Investigate top z-score metric, check recent deploys, scale or rollback" if anomaly else "No action"}
@app.get("/metrics",response_class=PlainTextResponse)
def metrics():
 return f"# HELP aiops_requests_total Total predictions\n# TYPE aiops_requests_total counter\naiops_requests_total {REQ['total']}\n# HELP aiops_anomalies_total Anomalies detected\n# TYPE aiops_anomalies_total counter\naiops_anomalies_total {REQ['anomalies']}\n# HELP aiops_uptime_seconds Uptime\n# TYPE aiops_uptime_seconds gauge\naiops_uptime_seconds {round(time.time()-START,1)}\n"

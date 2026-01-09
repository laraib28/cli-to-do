# Phase IV: Local Kubernetes Deployment with AI-Generated Infrastructure

**Phase**: IV - Local Kubernetes with Minikube
**Feature Branch**: `004-phase4-kubernetes`
**Created**: 2026-01-07
**Status**: Planning
**Prerequisites**: Phase I (CLI), Phase II (Web), Phase III (AI Chat) completed

---

## Objective

Deploy the Phase III Todo Chatbot on a local Kubernetes cluster using **Minikube**, where **all infrastructure code is generated via AI agents**. This phase demonstrates AI-first infrastructure-as-code workflows using the SpecKit Plus methodology.

**Critical Constraint**: No manual infrastructure code. All Dockerfiles, Kubernetes manifests, and Helm charts must be AI-generated.

---

## Table of Contents

1. [Architecture Overview](#architecture-overview)
2. [AI-First Infrastructure Workflow](#ai-first-infrastructure-workflow)
3. [Deliverables](#deliverables)
4. [SpecKit Plus Workflow](#speckit-plus-workflow)
5. [AI Agent Tools](#ai-agent-tools)
6. [Implementation Steps](#implementation-steps)
7. [Acceptance Criteria](#acceptance-criteria)
8. [Validation & Testing](#validation--testing)
9. [Troubleshooting](#troubleshooting)

---

## Architecture Overview

### Current State (Phase III)
```
Development Environment:
┌─────────────────────────────────────────────────┐
│  Local Machine                                  │
│  ├── Frontend (Next.js dev server :3000)        │
│  ├── Backend (FastAPI :8000)                    │
│  └── Database (Neon PostgreSQL - Cloud)         │
└─────────────────────────────────────────────────┘
```

### Target State (Phase IV - Minikube)
```
Local Kubernetes Cluster (Minikube):
┌────────────────────────────────────────────────────────────┐
│  Minikube Cluster                                          │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Ingress Controller (NGINX)                          │  │
│  │  - todo.local → Frontend Service                     │  │
│  │  - api.todo.local → Backend Service                  │  │
│  └───────────┬──────────────────────────────────────────┘  │
│              │                                              │
│  ┌───────────▼──────────────────────────────────────────┐  │
│  │  Frontend Deployment (Next.js)                       │  │
│  │  ┌──────────┐  ┌──────────┐                          │  │
│  │  │ Pod 1    │  │ Pod 2    │  (Replicas: 2)           │  │
│  │  └──────────┘  └──────────┘                          │  │
│  └───────────┬──────────────────────────────────────────┘  │
│              │                                              │
│  ┌───────────▼──────────────────────────────────────────┐  │
│  │  Backend Deployment (FastAPI)                        │  │
│  │  ┌──────────┐  ┌──────────┐                          │  │
│  │  │ Pod 1    │  │ Pod 2    │  (Replicas: 2)           │  │
│  │  └────┬─────┘  └────┬─────┘                          │  │
│  └───────┼─────────────┼────────────────────────────────┘  │
│          │             │                                    │
│          └──────┬──────┘                                    │
│                 │                                           │
│  ┌──────────────▼────────────────────────────────────────┐ │
│  │  External Services (Outside Cluster)                  │ │
│  │  ┌────────────────┐  ┌────────────────┐              │ │
│  │  │ Neon PostgreSQL│  │  OpenAI API    │              │ │
│  │  │  (Cloud/Remote)│  │  (External)    │              │ │
│  │  └────────────────┘  └────────────────┘              │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Secrets & ConfigMaps (K8s Native)                   │  │
│  │  - database-secret (DATABASE_URL)                    │  │
│  │  - openai-secret (OPENAI_API_KEY)                    │  │
│  │  - jwt-secret (JWT_SECRET)                           │  │
│  │  - frontend-config (API URL)                         │  │
│  │  - backend-config (CORS, env vars)                   │  │
│  └──────────────────────────────────────────────────────┘  │
└────────────────────────────────────────────────────────────┘
         │
         │ NodePort / Ingress
         ▼
    Host Machine (localhost)
    - http://todo.local
    - http://api.todo.local
```

### Technology Stack

| Component | Technology | Purpose |
|-----------|------------|---------|
| **Local Cluster** | Minikube | Single-node Kubernetes cluster for local dev |
| **Container Runtime** | Docker | Container engine (via Minikube) |
| **Package Manager** | Helm 3 | Kubernetes application packaging |
| **Ingress** | NGINX Ingress Controller | HTTP routing and load balancing |
| **AI Tools** | Claude Code, kubectl-ai, kagent | Infrastructure generation and operations |
| **Container Registry** | Local Docker Registry | Store built images locally |

---

## AI-First Infrastructure Workflow

### Core Principle: Zero Manual Infrastructure Code

**Prohibited**:
- ❌ Manually writing Dockerfiles
- ❌ Manually writing Kubernetes YAML manifests
- ❌ Manually creating Helm charts
- ❌ Copy-pasting infrastructure templates

**Required**:
- ✅ AI agent generates all Dockerfiles based on application code analysis
- ✅ AI agent generates Kubernetes manifests from requirements
- ✅ AI agent converts manifests to Helm charts
- ✅ AI-assisted kubectl operations (kubectl-ai)
- ✅ SpecKit Plus workflow for all infrastructure tasks

### AI Agent Responsibilities

#### 1. **Dockerfile Generation Agent**
- Analyzes application source code (frontend/backend)
- Determines optimal base images (node:20-alpine, python:3.12-slim)
- Generates multi-stage builds for optimization
- Adds security best practices (non-root users, minimal layers)
- Creates health check endpoints

#### 2. **Kubernetes Manifest Generation Agent**
- Translates application requirements to K8s resources
- Generates Deployments, Services, ConfigMaps, Secrets
- Configures resource requests/limits based on app profiling
- Adds readiness/liveness probes
- Creates Ingress rules

#### 3. **Helm Chart Generator Agent**
- Converts raw K8s manifests to parameterized Helm charts
- Creates values.yaml with sensible defaults
- Adds templating for environment-specific overrides
- Generates Chart.yaml with metadata

#### 4. **Operations Assistant (kubectl-ai / kagent)**
- Natural language kubectl commands
- Debugging assistance
- Log aggregation and analysis
- Resource optimization recommendations

---

## Deliverables

### 1. AI-Generated Dockerfiles

**Output Location**: Generated by AI, saved to project

- `/frontend/Dockerfile` - Multi-stage Next.js build
- `/backend/Dockerfile` - Multi-stage FastAPI build

**Requirements**:
- Base images: `node:20-alpine` (frontend), `python:3.12-slim` (backend)
- Multi-stage builds to minimize image size
- Non-root user execution
- Health check endpoints
- Production-ready optimizations

### 2. Docker Images

**Images** (built locally, stored in Minikube registry):
- `todo-frontend:latest`
- `todo-backend:latest`

**Build Process**: AI-assisted via Claude Code or similar agent

### 3. AI-Generated Kubernetes Manifests

**Output Location**: `/k8s/` directory

Generated manifests:
- `namespace.yaml` - todo-app namespace
- `frontend-deployment.yaml` - Frontend deployment (2 replicas)
- `frontend-service.yaml` - ClusterIP service
- `backend-deployment.yaml` - Backend deployment (2 replicas)
- `backend-service.yaml` - ClusterIP service
- `configmap.yaml` - Environment configuration
- `secret.yaml` - Sensitive credentials
- `ingress.yaml` - HTTP routing rules

### 4. AI-Generated Helm Charts

**Output Location**: `/helm/` directory

```
helm/
├── todo-app/
│   ├── Chart.yaml              # AI-generated chart metadata
│   ├── values.yaml             # AI-generated default values
│   └── templates/
│       ├── namespace.yaml
│       ├── deployment-frontend.yaml
│       ├── deployment-backend.yaml
│       ├── service-frontend.yaml
│       ├── service-backend.yaml
│       ├── configmap.yaml
│       ├── secret.yaml
│       ├── ingress.yaml
│       └── NOTES.txt          # Post-install instructions
```

### 5. Running Application on Minikube

**Verified Outputs**:
- All pods in `Running` state
- Services accessible via Ingress
- Health checks passing
- Logs streaming successfully

---

## SpecKit Plus Workflow

### Phase IV Tasks (AI-Generated Infrastructure)

Follow SpecKit Plus workflow strictly:

```bash
# 1. Create feature specification
/sp.plan   # Generate implementation plan for Phase IV

# 2. Generate task breakdown
/sp.tasks  # Create atomic tasks for infrastructure generation

# 3. Execute tasks with AI agents
/sp.implement  # AI agents generate Dockerfiles, manifests, Helm charts

# 4. Create ADRs for architectural decisions
/sp.adr "Minikube as local Kubernetes platform"
/sp.adr "Helm for application packaging"
/sp.adr "AI-generated infrastructure code"

# 5. Commit and create PR
/sp.git.commit_pr
```

### Task Breakdown Example

**Tasks (generated by `/sp.tasks`)**:

1. **Setup Minikube Environment**
   - Install Minikube
   - Install kubectl
   - Install Helm 3
   - Start Minikube cluster
   - Enable Ingress addon

2. **AI-Generate Frontend Dockerfile**
   - Agent analyzes `/frontend` code structure
   - Generates multi-stage Dockerfile for Next.js
   - Validates build locally
   - Saves to `/frontend/Dockerfile`

3. **AI-Generate Backend Dockerfile**
   - Agent analyzes `/backend` code structure
   - Generates multi-stage Dockerfile for FastAPI
   - Adds health check endpoint
   - Saves to `/backend/Dockerfile`

4. **Build and Tag Docker Images**
   - Build frontend image: `docker build -t todo-frontend:latest ./frontend`
   - Build backend image: `docker build -t todo-backend:latest ./backend`
   - Load images into Minikube: `minikube image load`

5. **AI-Generate Kubernetes Manifests**
   - Agent generates namespace.yaml
   - Agent generates frontend deployment (2 replicas, resource limits)
   - Agent generates backend deployment (2 replicas, resource limits)
   - Agent generates services (ClusterIP)
   - Agent generates ConfigMap (NEXT_PUBLIC_API_URL, CORS_ORIGINS)
   - Agent generates Secret (DATABASE_URL, OPENAI_API_KEY, JWT_SECRET)
   - Agent generates Ingress (todo.local routing)

6. **Validate Manifests**
   - Run `kubectl apply --dry-run=client` on all manifests
   - Fix any validation errors with AI assistance
   - Commit validated manifests

7. **AI-Generate Helm Charts**
   - Agent converts manifests to Helm templates
   - Agent generates `Chart.yaml` with metadata
   - Agent generates `values.yaml` with defaults
   - Agent creates parameterized templates
   - Agent generates NOTES.txt with usage instructions

8. **Deploy with Helm**
   - Create namespace: `kubectl create namespace todo-app`
   - Install Helm chart: `helm install todo-app ./helm/todo-app -n todo-app`
   - Verify deployment: `kubectl get pods -n todo-app`

9. **Configure Ingress**
   - Update `/etc/hosts`: `127.0.0.1 todo.local api.todo.local`
   - Verify Ingress: `kubectl get ingress -n todo-app`
   - Access app: `http://todo.local`

10. **Validation & Testing**
    - Test frontend accessibility
    - Test backend API endpoints
    - Verify AI chat functionality
    - Test scaling: `kubectl scale deployment/todo-backend --replicas=3 -n todo-app`
    - Check health probes: `kubectl describe pod <pod-name> -n todo-app`

---

## AI Agent Tools

### 1. Claude Code (Primary Infrastructure Generator)

**Capabilities**:
- Generate Dockerfiles from source code analysis
- Create Kubernetes manifests from requirements
- Convert manifests to Helm charts
- Provide troubleshooting guidance

**Example Prompts**:

```
"Generate a production-ready multi-stage Dockerfile for a Next.js 16 application
located in /frontend. Use node:20-alpine base, create non-root user, add health checks."

"Create Kubernetes deployment manifest for FastAPI backend with 2 replicas,
200m CPU request, 256Mi memory request, readiness probe on /health endpoint."

"Convert the Kubernetes manifests in /k8s/ to a Helm chart with parameterized
values for replicas, image tags, and resource limits."
```

### 2. kubectl-ai (Natural Language kubectl)

**Installation**:
```bash
# Install kubectl-ai plugin
kubectl krew install ai
```

**Usage**:
```bash
# Natural language queries
kubectl ai "show me all pods in todo-app namespace that are not running"
kubectl ai "scale the backend deployment to 3 replicas"
kubectl ai "get logs from the frontend pod that crashed"
kubectl ai "why is the backend pod in CrashLoopBackOff?"
```

### 3. kagent (Kubernetes AI Agent)

**Capabilities**:
- Automated troubleshooting
- Resource optimization
- Configuration validation
- Security scanning

**Example Commands**:
```bash
kagent diagnose todo-app
kagent optimize deployment/todo-backend
kagent scan security
```

### 4. AI-Assisted Helm Operations

**Helm + AI**:
```bash
# AI generates values overrides
helm install todo-app ./helm/todo-app -n todo-app \
  --set frontend.replicas=3 \
  --set backend.resources.limits.memory=1Gi
```

---

## Implementation Steps

### Step 1: Environment Setup (AI-Assisted)

**Tools Required**:
- Docker Desktop (with Kubernetes enabled) OR
- Minikube + kubectl + Helm

**AI-Assisted Setup**:
```bash
# Use AI agent to generate setup script
# Prompt: "Generate a bash script to install Minikube, kubectl, and Helm on macOS/Linux"

# Expected output: setup-minikube.sh
chmod +x setup-minikube.sh
./setup-minikube.sh

# Start Minikube
minikube start --cpus=4 --memory=8192 --driver=docker

# Enable addons
minikube addons enable ingress
minikube addons enable metrics-server

# Verify
kubectl cluster-info
kubectl get nodes
```

### Step 2: AI-Generate Dockerfiles

**Prompt for Frontend Dockerfile**:
```
Analyze the Next.js application in /frontend and generate a production-ready
Dockerfile with these requirements:
- Multi-stage build
- Base image: node:20-alpine
- Install dependencies in separate stage
- Build Next.js app with optimizations
- Use standalone output mode
- Run as non-root user (uid 1001)
- Expose port 3000
- Health check on GET /
```

**Prompt for Backend Dockerfile**:
```
Analyze the FastAPI application in /backend and generate a production-ready
Dockerfile with these requirements:
- Multi-stage build
- Base image: python:3.12-slim
- Install system dependencies (gcc, postgresql-client)
- Install Python dependencies from requirements.txt
- Run as non-root user (uid 1001)
- Expose port 8000
- Health check on GET /health
- Use uvicorn as ASGI server
```

**Action**: Save AI-generated Dockerfiles to respective directories

### Step 3: Build and Load Images

```bash
# Build images
docker build -t todo-frontend:latest ./frontend
docker build -t todo-backend:latest ./backend

# Load into Minikube
minikube image load todo-frontend:latest
minikube image load todo-backend:latest

# Verify
minikube image ls | grep todo
```

### Step 4: AI-Generate Kubernetes Manifests

**Prompt for Namespace**:
```
Generate a Kubernetes namespace manifest for namespace 'todo-app' with labels:
- app: todo-app
- environment: local
```

**Prompt for Frontend Deployment**:
```
Generate a Kubernetes Deployment manifest with these specs:
- Name: todo-frontend
- Namespace: todo-app
- Replicas: 2
- Image: todo-frontend:latest
- ImagePullPolicy: Never (local image)
- Port: 3000
- Environment variables from ConfigMap: frontend-config
- Resources: request 100m CPU, 128Mi memory; limit 500m CPU, 512Mi memory
- Liveness probe: HTTP GET / on port 3000, initial delay 30s
- Readiness probe: HTTP GET / on port 3000, initial delay 10s
```

**Prompt for Backend Deployment**:
```
Generate a Kubernetes Deployment manifest with these specs:
- Name: todo-backend
- Namespace: todo-app
- Replicas: 2
- Image: todo-backend:latest
- ImagePullPolicy: Never (local image)
- Port: 8000
- Environment variables from Secret: database-secret, openai-secret, jwt-secret
- Environment variables from ConfigMap: backend-config
- Resources: request 200m CPU, 256Mi memory; limit 1000m CPU, 1Gi memory
- Liveness probe: HTTP GET /health on port 8000, initial delay 30s
- Readiness probe: HTTP GET /health on port 8000, initial delay 10s
```

**Prompt for Services**:
```
Generate Kubernetes Service manifests:
1. todo-frontend service: ClusterIP, port 80 → targetPort 3000
2. todo-backend service: ClusterIP, port 80 → targetPort 8000
Both in namespace todo-app
```

**Prompt for ConfigMap**:
```
Generate a Kubernetes ConfigMap manifest with:
- Name: app-config
- Namespace: todo-app
- Data:
  - NEXT_PUBLIC_API_URL: "http://api.todo.local"
  - CORS_ORIGINS: "http://todo.local"
  - LOG_LEVEL: "INFO"
  - OPENAI_MODEL: "gpt-4o"
```

**Prompt for Secret** (Base64 encoded):
```
Generate a Kubernetes Secret manifest with:
- Name: app-secrets
- Namespace: todo-app
- Type: Opaque
- Data (base64 encoded):
  - DATABASE_URL: <your-neon-database-url>
  - OPENAI_API_KEY: <your-openai-key>
  - JWT_SECRET: <generate-random-secret>
```

**Prompt for Ingress**:
```
Generate a Kubernetes Ingress manifest with:
- Name: todo-ingress
- Namespace: todo-app
- IngressClassName: nginx
- Rules:
  1. Host: todo.local → Service: todo-frontend, Port: 80
  2. Host: api.todo.local → Service: todo-backend, Port: 80
```

**Action**: Save all AI-generated manifests to `/k8s/` directory

### Step 5: Validate and Apply Manifests

```bash
# Validate syntax
kubectl apply --dry-run=client -f k8s/

# Apply to cluster
kubectl apply -f k8s/

# Verify resources
kubectl get all -n todo-app
kubectl get ingress -n todo-app
kubectl get configmap -n todo-app
kubectl get secret -n todo-app
```

### Step 6: AI-Generate Helm Chart

**Prompt for Helm Chart Conversion**:
```
Convert the Kubernetes manifests in /k8s/ to a Helm chart with:
- Chart name: todo-app
- Chart version: 0.1.0
- App version: 1.0.0
- Parameterize:
  - Replica counts (frontend, backend)
  - Image names and tags
  - Resource requests/limits
  - Ingress host names
  - ConfigMap values
- Create values.yaml with sensible defaults for local Minikube deployment
- Generate NOTES.txt with post-install instructions
```

**Expected Output Structure**:
```
helm/todo-app/
├── Chart.yaml
├── values.yaml
└── templates/
    ├── _helpers.tpl
    ├── namespace.yaml
    ├── configmap.yaml
    ├── secret.yaml
    ├── deployment-frontend.yaml
    ├── deployment-backend.yaml
    ├── service-frontend.yaml
    ├── service-backend.yaml
    ├── ingress.yaml
    └── NOTES.txt
```

**Action**: Review and save AI-generated Helm chart to `/helm/todo-app/`

### Step 7: Deploy with Helm

```bash
# Validate chart
helm lint ./helm/todo-app

# Install chart
helm install todo-app ./helm/todo-app -n todo-app --create-namespace

# Verify deployment
helm list -n todo-app
kubectl get pods -n todo-app

# View post-install notes
helm get notes todo-app -n todo-app
```

### Step 8: Configure Local DNS

```bash
# Get Minikube IP
minikube ip

# Add to /etc/hosts (requires sudo)
echo "$(minikube ip) todo.local api.todo.local" | sudo tee -a /etc/hosts
```

### Step 9: Access Application

```bash
# Open in browser
minikube service todo-frontend -n todo-app --url

# Or via Ingress
open http://todo.local

# Test backend API
curl http://api.todo.local/health
```

### Step 10: AI-Assisted Verification

**Use kubectl-ai for natural language queries**:
```bash
kubectl ai "show me the status of all pods in todo-app namespace"
kubectl ai "get logs from the backend pod"
kubectl ai "describe the ingress configuration"
kubectl ai "check if all health checks are passing"
```

---

## Acceptance Criteria

### Functional Requirements

✅ **Criterion 1: All Pods Running**
```bash
kubectl get pods -n todo-app
# Expected: All pods in "Running" status, Ready 1/1
```

✅ **Criterion 2: Frontend Accessible**
```bash
curl -I http://todo.local
# Expected: HTTP 200 OK
```

✅ **Criterion 3: Backend Reachable**
```bash
curl http://api.todo.local/health
# Expected: {"status": "healthy"}
```

✅ **Criterion 4: Services Resolving**
```bash
kubectl get svc -n todo-app
# Expected: ClusterIP services for frontend and backend
```

✅ **Criterion 5: Ingress Configured**
```bash
kubectl get ingress -n todo-app
# Expected: Ingress with rules for todo.local and api.todo.local
```

✅ **Criterion 6: ConfigMaps and Secrets Created**
```bash
kubectl get configmap,secret -n todo-app
# Expected: app-config ConfigMap and app-secrets Secret
```

✅ **Criterion 7: Helm Install Success**
```bash
helm list -n todo-app
# Expected: todo-app chart deployed successfully
```

✅ **Criterion 8: Health Probes Passing**
```bash
kubectl describe pod <pod-name> -n todo-app | grep -A 5 "Liveness\|Readiness"
# Expected: All probes successful
```

### AI-Generated Infrastructure Requirements

✅ **Criterion 9: Zero Manual Infrastructure Code**
- All Dockerfiles generated by AI (verified by git history)
- All K8s manifests generated by AI (verified by git history)
- All Helm charts generated by AI (verified by git history)

✅ **Criterion 10: SpecKit Plus Workflow Followed**
- spec.md created
- plan.md generated via `/sp.plan`
- tasks.md generated via `/sp.tasks`
- ADRs created for key decisions
- PHRs recorded for all prompts

---

## Validation & Testing

### Test 1: Pod Health

```bash
# Check all pods are running
kubectl get pods -n todo-app -o wide

# Check pod logs for errors
kubectl logs -n todo-app -l app=todo-frontend --tail=50
kubectl logs -n todo-app -l app=todo-backend --tail=50
```

### Test 2: Service Connectivity

```bash
# Port-forward to test services directly
kubectl port-forward -n todo-app svc/todo-frontend 3000:80
kubectl port-forward -n todo-app svc/todo-backend 8000:80

# Test frontend
curl http://localhost:3000

# Test backend
curl http://localhost:8000/health
```

### Test 3: Ingress Routing

```bash
# Verify Ingress address
kubectl get ingress -n todo-app

# Test HTTP requests
curl -H "Host: todo.local" http://$(minikube ip)
curl -H "Host: api.todo.local" http://$(minikube ip)/health
```

### Test 4: Scaling

```bash
# Scale up backend
kubectl scale deployment/todo-backend --replicas=3 -n todo-app

# Verify scaling
kubectl get pods -n todo-app -l app=todo-backend

# Scale down
kubectl scale deployment/todo-backend --replicas=2 -n todo-app
```

### Test 5: Configuration Updates

```bash
# Update ConfigMap
kubectl edit configmap app-config -n todo-app

# Restart deployments to pick up changes
kubectl rollout restart deployment/todo-frontend -n todo-app
kubectl rollout restart deployment/todo-backend -n todo-app

# Verify rollout
kubectl rollout status deployment/todo-frontend -n todo-app
kubectl rollout status deployment/todo-backend -n todo-app
```

### Test 6: AI Chat Functionality

```bash
# Access frontend
open http://todo.local

# Test complete workflow:
1. Register user
2. Login
3. Navigate to /chat
4. Send message: "Add buy milk"
5. Verify task created in database
6. Send message: "Show my tasks"
7. Verify AI lists task
```

---

## Troubleshooting

### Issue 1: Pods Not Starting

**Symptom**: Pods stuck in `ImagePullBackOff` or `ErrImagePull`

**AI-Assisted Diagnosis**:
```bash
kubectl ai "why are my pods not starting in todo-app namespace?"
```

**Solution**:
```bash
# Verify images are loaded in Minikube
minikube image ls | grep todo

# If missing, reload images
docker build -t todo-frontend:latest ./frontend
docker build -t todo-backend:latest ./backend
minikube image load todo-frontend:latest
minikube image load todo-backend:latest

# Ensure ImagePullPolicy is "Never" in deployments
kubectl get deployment -n todo-app -o yaml | grep imagePullPolicy
```

### Issue 2: Ingress Not Routing

**Symptom**: `curl http://todo.local` returns connection refused

**AI-Assisted Diagnosis**:
```bash
kubectl ai "debug ingress routing issues in todo-app namespace"
```

**Solution**:
```bash
# Verify Ingress addon is enabled
minikube addons list | grep ingress

# Enable if disabled
minikube addons enable ingress

# Check Ingress controller pods
kubectl get pods -n ingress-nginx

# Verify /etc/hosts entry
cat /etc/hosts | grep todo.local

# Add if missing
echo "$(minikube ip) todo.local api.todo.local" | sudo tee -a /etc/hosts
```

### Issue 3: Backend CrashLoopBackOff

**Symptom**: Backend pods restarting repeatedly

**AI-Assisted Diagnosis**:
```bash
kubectl ai "analyze crashloopbackoff for backend pods in todo-app"
```

**Solution**:
```bash
# Check logs
kubectl logs -n todo-app -l app=todo-backend --tail=100

# Common causes:
# 1. DATABASE_URL secret not set correctly
kubectl get secret app-secrets -n todo-app -o yaml

# 2. Missing OPENAI_API_KEY
kubectl describe pod <backend-pod> -n todo-app | grep -A 10 Environment

# 3. Health check failing too early
kubectl describe pod <backend-pod> -n todo-app | grep -A 5 Liveness

# Fix: Update secret or increase initialDelaySeconds
```

### Issue 4: Frontend Can't Reach Backend

**Symptom**: Frontend loads but API calls fail

**AI-Assisted Diagnosis**:
```bash
kubectl ai "check network connectivity between frontend and backend pods"
```

**Solution**:
```bash
# Verify NEXT_PUBLIC_API_URL is set correctly
kubectl get configmap app-config -n todo-app -o yaml

# Update if incorrect (should be http://api.todo.local)
kubectl edit configmap app-config -n todo-app

# Restart frontend to pick up changes
kubectl rollout restart deployment/todo-frontend -n todo-app

# Test backend from within cluster
kubectl run -it --rm debug --image=busybox --restart=Never -n todo-app -- \
  wget -qO- http://todo-backend/health
```

### Issue 5: Helm Install Fails

**Symptom**: `helm install` returns validation errors

**AI-Assisted Fix**:
```bash
# Use AI to debug Helm chart
# Prompt: "Review this Helm chart for validation errors: <paste Chart.yaml>"

# Common fixes:
# 1. Invalid YAML syntax
helm lint ./helm/todo-app

# 2. Missing required values
helm template ./helm/todo-app --debug

# 3. Template rendering errors
helm install todo-app ./helm/todo-app -n todo-app --dry-run --debug
```

---

## Project Structure (AI-Generated)

```
to-do/
├── frontend/
│   ├── Dockerfile                 # ✨ AI-generated multi-stage Next.js
│   └── ... (Next.js app)
│
├── backend/
│   ├── Dockerfile                 # ✨ AI-generated multi-stage FastAPI
│   └── ... (FastAPI app)
│
├── k8s/                           # ✨ AI-generated Kubernetes manifests
│   ├── namespace.yaml
│   ├── configmap.yaml
│   ├── secret.yaml
│   ├── deployment-frontend.yaml
│   ├── deployment-backend.yaml
│   ├── service-frontend.yaml
│   ├── service-backend.yaml
│   └── ingress.yaml
│
├── helm/                          # ✨ AI-generated Helm chart
│   └── todo-app/
│       ├── Chart.yaml
│       ├── values.yaml
│       └── templates/
│           ├── _helpers.tpl
│           ├── namespace.yaml
│           ├── configmap.yaml
│           ├── secret.yaml
│           ├── deployment-frontend.yaml
│           ├── deployment-backend.yaml
│           ├── service-frontend.yaml
│           ├── service-backend.yaml
│           ├── ingress.yaml
│           └── NOTES.txt
│
├── specs/
│   └── 004-phase4-kubernetes/
│       ├── spec.md                # This file
│       ├── plan.md                # Generated by /sp.plan
│       ├── tasks.md               # Generated by /sp.tasks
│       └── adr/
│           ├── 001-minikube-local-k8s.md
│           ├── 002-helm-packaging.md
│           └── 003-ai-generated-infrastructure.md
│
├── .specify/
│   └── phase-4-kubernetes.md      # High-level overview
│
└── .claude/
    ├── agents/
    │   └── infrastructure-generator-agent.md  # New agent for Phase IV
    └── skills/
        ├── dockerfile-generation.md
        ├── kubernetes-manifest-generation.md
        └── helm-chart-generation.md
```

---

## AI Agent Documentation

Create new agent and skill docs in `.claude/`:

### Infrastructure Generator Agent

**File**: `.claude/agents/infrastructure-generator-agent.md`

**Role**: Generate production-ready infrastructure code (Dockerfiles, K8s manifests, Helm charts) from application requirements.

**Responsibilities**:
- Analyze application source code
- Generate optimized Dockerfiles
- Create Kubernetes manifests with best practices
- Convert manifests to parameterized Helm charts
- Validate generated infrastructure

**Tools**:
- Static code analysis
- Template generation
- YAML/JSON validation
- Helm linting

### Skills Documentation

Create skills docs for:
1. **dockerfile-generation.md** - Multi-stage Dockerfile creation
2. **kubernetes-manifest-generation.md** - K8s resource creation
3. **helm-chart-generation.md** - Helm chart templating

---

## Success Metrics

### Infrastructure as Code Quality

| Metric | Target | Validation |
|--------|--------|------------|
| Dockerfiles AI-generated | 100% | Git history shows AI commits |
| K8s manifests AI-generated | 100% | Git history shows AI commits |
| Helm charts AI-generated | 100% | Git history shows AI commits |
| Helm lint score | 0 errors | `helm lint` passes |
| K8s manifest validation | 0 errors | `kubectl apply --dry-run` passes |

### Application Performance

| Metric | Target | Validation |
|--------|--------|------------|
| Pod startup time | < 30s | `kubectl describe pod` events |
| Frontend response time | < 500ms | `curl -w "%{time_total}"` |
| Backend health check | < 100ms | Health endpoint latency |
| Replica scaling time | < 2min | `kubectl scale` + verify |

### Operational Excellence

| Metric | Target | Validation |
|--------|--------|------------|
| Deployment success rate | 100% | `helm install` succeeds |
| Health check pass rate | 100% | All probes green |
| Rollout success rate | 100% | `kubectl rollout status` |
| Zero manual infra code | 100% | Code review |

---

## ADRs (Architecture Decision Records)

### ADR-001: Minikube for Local Kubernetes

**Status**: Accepted

**Context**: Need local Kubernetes environment for Phase IV development and testing.

**Decision**: Use Minikube instead of Docker Desktop Kubernetes, kind, or k3s.

**Rationale**:
- Widely adopted in the Kubernetes community
- Easy to install and configure
- Good addon ecosystem (Ingress, metrics-server)
- Lightweight resource usage
- Consistent across macOS, Linux, Windows

**Consequences**:
- Developers must install Minikube separately
- Single-node cluster (no multi-node HA testing)
- Good enough for local development

---

### ADR-002: Helm for Application Packaging

**Status**: Accepted

**Context**: Need repeatable, parameterized Kubernetes deployments.

**Decision**: Use Helm 3 as the package manager for Kubernetes applications.

**Rationale**:
- Industry standard for K8s packaging
- Parameterized values for different environments
- Easy rollback (`helm rollback`)
- Template reusability
- Large ecosystem of community charts

**Consequences**:
- Developers must learn Helm templating syntax
- AI agents must generate valid Helm charts
- Additional abstraction layer over raw K8s manifests

---

### ADR-003: AI-Generated Infrastructure Code

**Status**: Accepted

**Context**: Want to demonstrate AI-first infrastructure workflows.

**Decision**: All infrastructure code (Dockerfiles, K8s manifests, Helm charts) must be AI-generated.

**Rationale**:
- Aligns with SpecKit Plus AI-first principles
- Demonstrates practical AI agent capabilities
- Faster iteration (no manual YAML writing)
- Consistency across all infrastructure code
- Educational value for AI-assisted DevOps

**Consequences**:
- Must validate all AI-generated code
- Requires clear prompts and specifications
- AI agents must understand Kubernetes best practices
- May need human review for complex scenarios

---

## References

- **Minikube Docs**: https://minikube.sigs.k8s.io/docs/
- **Kubectl Docs**: https://kubernetes.io/docs/reference/kubectl/
- **Helm Docs**: https://helm.sh/docs/
- **kubectl-ai**: https://github.com/sozercan/kubectl-ai
- **SpecKit Plus**: Project methodology documentation
- **Phase III Spec**: `/specs/003-phase3-ai-chatbot/spec.md`

---

**Last Updated**: 2026-01-07
**Phase**: IV - Local Kubernetes with AI-Generated Infrastructure
**Status**: Planning
**Next Step**: Run `/sp.plan` to generate implementation plan

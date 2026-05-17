# R2T2-FIP
## Real-Time Financial Risk & Transaction Intelligence Platform

R2T2-FIP is a full-stack real-time financial monitoring and fraud detection platform designed to simulate enterprise-grade banking transaction intelligence systems.

The platform continuously analyzes financial transactions, calculates dynamic risk scores, detects suspicious behavior patterns, and provides live monitoring dashboards for operational visibility.

Built with scalable backend architecture, JWT-based authentication, analytics pipelines, and cloud deployment infrastructure.

---

# Live Deployment

## Production URL
https://r2t2-fip.duckdns.org

---

# Features

## Authentication & Security
- JWT Authentication
- Role-Based Access Control (RBAC)
- Protected API Routes
- Secure Password Hashing
- API Rate Limiting
- HTTPS SSL Encryption

## Financial Monitoring
- Real-Time Transaction Monitoring
- Fraud Detection Engine
- Risk Score Analytics
- High-Risk Merchant Detection
- Suspicious Location Detection
- Transaction Volume Analytics

## Live Dashboard
- Live Transaction Feed
- Fraud Alert Monitoring
- KPI Analytics Dashboard
- Risk Distribution Visualization
- Auto-Refreshing Monitoring System
- Stress Test Simulation Controls

## Demo Simulation Engine
- Start/Stop Demo Controls
- High-Speed Transaction Simulation
- Fraud Burst Testing
- Real-Time Analytics Updates

## Cloud Infrastructure
- AWS EC2 Deployment
- NGINX Reverse Proxy
- PM2 Process Management
- PostgreSQL Database Hosting
- HTTPS with Let's Encrypt SSL
- Linux Server Configuration

---

# Tech Stack

## Frontend
- React.js
- Axios
- Recharts
- CSS3

## Backend
- FastAPI
- Python
- SQLAlchemy
- JWT Authentication
- Faker
- REST APIs

## Database
- PostgreSQL

## Infrastructure & DevOps
- AWS EC2
- Ubuntu Linux
- NGINX
- PM2
- GitHub
- SSL / HTTPS
- DuckDNS

---

# System Architecture

```text
User
  ↓
HTTPS
  ↓
NGINX Reverse Proxy
  ↓
React Frontend
  ↓
FastAPI Backend
  ↓
Fraud Detection Engine
  ↓
PostgreSQL Database
```

---

# Fraud Detection Logic

The system dynamically evaluates:
- transaction amount
- transaction frequency
- merchant risk
- suspicious locations
- device/IP anomalies

Transactions exceeding risk thresholds are automatically flagged as fraudulent.

---

# Key Engineering Concepts Implemented

- Real-Time Data Monitoring
- Event-Driven Simulation
- REST API Architecture
- Authentication & Authorization
- Cloud Deployment
- Reverse Proxy Architecture
- Backend Process Management
- Production HTTPS Configuration
- Stateful Dashboard Polling
- Financial Risk Analytics

---

# Deployment Architecture

The application is fully deployed on AWS EC2 using:

- Ubuntu Linux Server
- NGINX Reverse Proxy
- PM2 Background Process Manager
- PostgreSQL Database
- SSL Certificates via Let's Encrypt
- HTTPS Domain Configuration

---

# Local Setup

## Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/R2T2-FIP.git

cd R2T2-FIP
```

---

# Backend Setup

```bash
cd backend

python -m venv venv

source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run backend:

```bash
uvicorn app.main:app --reload
```

---

# Frontend Setup

```bash
cd frontend

npm install

npm run dev
```

---

# API Documentation

FastAPI Swagger Docs:

```text
http://localhost:8000/docs
```

Production:

```text
https://r2t2-fip.duckdns.org/docs
```

---

# Demo Workflow

1. Register/Login
2. Open Dashboard
3. Click "Start Demo"
4. Live transactions begin streaming
5. Fraud alerts update dynamically
6. Analytics update in real-time

---

# Future Improvements

- WebSocket Real-Time Streaming
- Kafka Event Pipelines
- Redis Caching
- AI/ML Fraud Detection Models
- Admin Investigation Panel
- Multi-Bank Simulation
- Transaction Graph Analysis
- Audit Trail System
- Docker & Kubernetes Deployment
- CI/CD Automation Pipelines

---

# Project Goal

The goal of R2T2-FIP is to simulate how modern financial institutions monitor transactions, detect fraud patterns, and manage operational financial intelligence systems in real time.

---

# Author

Vedant Kadlak


# Self-Healing LLM DevOps System

## 🚀 Overview
AI-powered system that detects failures, analyzes logs using a local LLM (Ollama), and automatically applies fixes.

## 🧠 Features
- FastAPI app with failure simulation
- Dockerized multi-service architecture
- LLM-based log analysis
- Automated recovery actions

## ⚙️ Tech Stack
- Docker
- FastAPI
- Ollama (local LLM)
- Python

## ▶️ Run
docker compose up --build

## 📊 Architecture
App → Monitor → LLM → Automation

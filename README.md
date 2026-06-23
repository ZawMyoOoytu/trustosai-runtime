# TrustOsAi Runtime

Graph-based AI execution runtime with lightweight policy transformation, execution tracking, and cost estimation for agent workflows.

## Features
- AI execution graph engine
- Policy transformation layer
- Execution logging
- Cost estimation system

## API

- POST /api/run-agent
- GET /api/executions

## Run

```bash
uvicorn app.main:app --reload

# AI DevOps Platform

A reference architecture for deploying AI-powered applications using modern DevOps practices.

This repository demonstrates how to build and deploy scalable AI services using containerized infrastructure, Kubernetes, and Infrastructure as Code.

---

## Architecture

User
│
API Gateway
│
FastAPI API
│
LLM Inference Service
│
Vector Database
│
External APIs

---

## Tech Stack

Python  
FastAPI  
Docker  
Kubernetes  
Terraform  
AWS EKS  
Prometheus / Grafana  

---

## Features

• containerized AI services  
• scalable LLM inference API  
• vector database integration  
• Kubernetes autoscaling  
• infrastructure as code  
• observability with Prometheus  
• CI/CD ready architecture  

---

## Deployment

Provision infrastructure:

terraform apply

Deploy services:

kubectl apply -f k8s/

---

## Example API call

POST /infer

{
 "prompt": "Explain DevOps in one sentence"
}

# AutoStream – Social-to-Lead Conversational AI Agent

## Overview
AutoStream is a fictional SaaS platform that provides automated video editing tools for content creators. This project implements a conversational AI agent that converts user conversations into qualified business leads. The agent is capable of identifying user intent, answering product and pricing questions using a local knowledge base (RAG), detecting high-intent users, and triggering a backend lead capture workflow.

---

## Features
- Intent detection (Greeting, Product Inquiry, High-Intent Lead)
- RAG-powered knowledge retrieval using a local JSON file
- Stateful multi-turn conversation handling
- Controlled tool execution for lead capture
- CLI-based demo for easy testing

---

## How to Run the Project Locally

### Prerequisites
- Python 3.9 or higher

### Steps
1. Clone the repository
2. Navigate to the project directory
3. Run the agent:
   ```bash
   python agent.py

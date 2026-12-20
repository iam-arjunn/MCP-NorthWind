![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

# MCP-NorthWind

A lightweight Python **Model Context Protocol (MCP)** server that exposes Northwind data as AI-callable tools, preconfigured for deployment on **SAP BTP (Cloud Foundry)**.

---

## Overview

**MCP-NorthWind** provides a clean, modular bridge between AI assistants/agent workflows and the Northwind data service. It separates configuration, data access, MCP server setup, and tool definitions so you can easily extend it with new endpoints or deploy it directly to Cloud Foundry.

## Project Structure

```text
MCP-NorthWind/
├── app/
│   ├── config.py        # Application and environment configuration
│   ├── northwind.py     # Northwind data service integration
│   ├── server.py        # MCP server initialization and setup
│   └── tools.py         # Exposed MCP tool definitions
├── main.py              # Application entry point
├── manifest.yml         # Cloud Foundry deployment descriptor
├── Procfile             # Process start command for Cloud Foundry
├── runtime.txt          # Python runtime version specification
├── requirements.txt     # Python dependencies
├── .cfignore            # Files excluded during Cloud Foundry push
├── test.py              # Basic verification / test script
├── image.png            # SAP BTP deployment screenshot
└── image-1.png          # Post-deployment health check screenshot
```

## Prerequisites

- **Python 3.13** (as specified in `runtime.txt` and compiled environment)
- **Cloud Foundry CLI (`cf`)** installed and authenticated to your SAP BTP subaccount/space
- Access to the Northwind OData / API service

---

## Local Setup & Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com/iam-arjunn/MCP-NorthWind.git
   cd MCP-NorthWind
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the server locally:**
   ```bash
   python main.py
   ```

4. **Run the test script:**
   ```bash
   python test.py
   ```

---

## Deployment to SAP BTP (Cloud Foundry)

This repository includes `manifest.yml`, `Procfile`, `runtime.txt`, and `.cfignore` for direct deployment to SAP BTP Cloud Foundry.

1. **Log in to your SAP BTP Cloud Foundry endpoint:**
   ```bash
   cf login -a <YOUR_CF_API_ENDPOINT>
   ```

2. **Target your org and space:**
   ```bash
   cf target -o <YOUR_ORG> -s <YOUR_SPACE>
   ```

3. **Push the application:**
   ```bash
   cf push
   ```

---

## Deployment & Health Check Screenshots

### 1. SAP BTP Deployment
![alt text](image-1.png)

### 2. Health Check After Deployment
![alt text](image.png)

---

## Quick Maintenance Tip

- **`.gitignore`:** Currently empty—consider adding `__pycache__/` and `*.pyc` to `.gitignore` so compiled Python bytecode files aren't tracked in Git.

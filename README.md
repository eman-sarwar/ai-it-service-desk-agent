# AI IT Service Desk Agent

**An AI-powered IT service desk automation system built with Python, FastAPI, Google Gemini and n8n.**

<em>Project Status: In Progress</em>

## Overview

The AI IT Service Desk Agent is a personal AI automation engineering project focused on streamlining employee IT support requests through intelligent ticket analysis and workflow automation.

The system is designed to receive IT support tickets, classify issues, recommend priority levels, retrieve relevant troubleshooting knowledge, and eventually automate approved resolutions while escalating sensitive or uncertain cases to human support staff.

The goal is to demonstrate how AI models, backend APIs, databases and workflow automation can work together in a practical enterprise-style application.

## Current Features

The following components have been implemented and tested:

- **Ticket Management:** Create, retrieve, list and resolve IT support tickets.
- **REST API:** FastAPI endpoints with request validation and interactive Swagger documentation.
- **Persistent Storage:** SQLite database for storing tickets and maintaining records across server restarts.
- **AI Ticket Classification:** Google Gemini integration for analysing ticket descriptions.
- **Structured AI Output:** Pydantic validation for category, suggested priority, summary, confidence score, human-review flag and rationale.
- **Workflow Automation:** n8n webhook workflow that receives ticket requests and forwards them to the FastAPI backend.
- **Automated Testing:** pytest tests covering ticket models, validation, ticket management and analysis schemas.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| FastAPI | REST API and backend |
| SQLite | Persistent ticket storage |
| Google Gemini | AI-powered ticket analysis |
| Google GenAI SDK | Gemini API integration |
| Pydantic | Structured data validation |
| n8n | Workflow automation and orchestration |
| pytest | Automated testing |
| Git | Version control |

## System Architecture

The current implementation follows this basic flow:

```text
       Employee / Ticket Request
                  |
                  v
             n8n Webhook
                  |
                  v
          FastAPI Backend
                  |
                  v
          Ticket Management
                  |
                  v
            SQLite Database
```

The AI classification component has also been implemented and manually tested:

```text
       Ticket Subject & Description
                  |
                  v
           Gemini Classifier
                  |
                  v
        Structured AI Analysis
                  |
                  v
          Pydantic Validation
                  |
                  v
     Category / Priority / Confidence
       Summary / Human Review
```

The next integration milestone is connecting AI analysis directly into the ticket-processing workflow.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API availability |
| POST | `/tickets` | Create a new support ticket |
| GET | `/tickets` | Retrieve all tickets |
| GET | `/tickets/{ticket_id}` | Retrieve a ticket by ID |
| PATCH | `/tickets/{ticket_id}/resolve` | Resolve a ticket |

Interactive API documentation is available at:

```text
http://localhost:8000/docs
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-it-service-desk-agent.git
cd ai-it-service-desk-agent
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**macOS / Linux**
```bash
source .venv/bin/activate
```

**Windows**
```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=your_configured_gemini_model
```

Never commit your `.env` file or expose your API key.

### 5. Start the FastAPI server

```bash
uvicorn app.api:app --reload --port 8000
```

Visit `http://localhost:8000/docs` to explore and test the API.

### 6. Run automated tests

```bash
python -m pytest -v
```

### 7. Test the AI classifier

The standalone Gemini integration test can be run with:

```bash
python -m tests.test_classifier_manual
```

This requires a valid Gemini API key and internet connectivity.

## n8n Workflow Automation

A local n8n workflow named **AI IT Service Desk - Ticket Intake** has been implemented.

Current workflow:

1. Receives a POST request through a webhook.
2. Forwards the ticket information to the FastAPI backend.
3. Returns the backend response through a Respond to Webhook node.
4. Stores the ticket in the SQLite database through the backend.

Example webhook request:

```bash
curl -X POST \
"http://localhost:5678/webhook-test/service-desk/tickets" \
-H "Content-Type: application/json" \
-d '{
  "employee_name": "Ali Khan",
  "employee_email": "ali@company.com",
  "subject": "VPN connection issue",
  "description": "Cannot connect to company VPN",
  "priority": "high"
}'
```

## AI Ticket Analysis

The Gemini classifier is designed to generate structured analysis containing:

| Field | Description |
|---|---|
| Category | Hardware, software, network, account access, email or other |
| Suggested Priority | Low, medium, high or critical |
| Summary | Concise description of the issue |
| Confidence | Model confidence score between 0 and 1 |
| Human Review | Whether the case requires human attention |
| Rationale | Explanation supporting the recommendation |

The application uses structured output validation to ensure that AI responses conform to the expected schema.

## Development Roadmap

The project is being developed incrementally.

- [x] Ticket creation and lifecycle management
- [x] SQLite database integration
- [x] FastAPI REST endpoints
- [x] Automated tests for core ticket functionality
- [x] Pydantic-based ticket analysis schema
- [x] Google Gemini classifier integration
- [x] n8n webhook-based ticket intake
- [ ] Persist AI analysis results and expose analysis retrieval endpoint
- [ ] Connect AI classification to the n8n workflow
- [ ] Implement automated priority-based routing
- [ ] Build an IT knowledge base using Retrieval-Augmented Generation (RAG)
- [ ] Implement controlled automated actions using simulated IT tools
- [ ] Add human approval and escalation workflows
- [ ] Implement execution logs and monitoring
- [ ] Evaluate classification and retrieval performance
- [ ] Migrate to PostgreSQL
- [ ] Dockerize the application
- [ ] Build a demonstration dashboard

## Engineering Principles

The project follows several important design principles:

- **Human oversight:** Sensitive or uncertain operations should require human approval.
- **Controlled AI execution:** AI recommendations must not independently grant access or execute unrestricted operations.
- **Structured outputs:** AI responses are validated before being consumed by application logic.
- **Separation of responsibilities:** FastAPI handles backend operations and business logic, while n8n coordinates workflows and integrations.
- **Testability:** Core application behaviour is tested independently of external AI services.
- **Security:** API credentials and local environment files are excluded from version control.

## Project Scope and Limitations

This is currently a local development prototype, not a production-ready enterprise service desk.

It uses simulated employee support requests and does not connect to real corporate infrastructure or perform actual password resets, account modifications or other privileged IT operations.

AI classification has been manually tested, but formal accuracy benchmarks and evaluation metrics have not yet been established.

## Author

Developed as a personal portfolio project to explore practical applications of:

- AI Engineering
- AI Automation
- Backend Development
- LLM Integration
- Workflow Orchestration
- Human-in-the-Loop Systems

**Project Status:** Actively under development.
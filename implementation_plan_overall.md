# Implementation Plan: Polaris AI Assignment Evaluation Platform (Agentic Architecture)

This plan outlines the architecture and implementation strategy for building the Polaris AI Assignment Evaluation Platform, heavily leveraging **Agent Design Patterns** (using frameworks like LangGraph and LangChain) to orchestrate the grading of Mathematics, Data Science, and Theory assignments from PDFs and Images.

## User Review Required

> [!IMPORTANT]
> **Tech Stack Confirmation**
> The design proposes using Python (FastAPI), LangGraph (for multi-agent workflows), and Gemini/Vertex AI. Do you have any preferences for the LLM (e.g., OpenAI vs. Gemini) or the orchestration framework (e.g., LangGraph vs. Autogen vs. CrewAI)?

> [!WARNING]
> **Execution Environment**
> Evaluating Data Science notebooks securely requires a sandbox environment. Should we implement a basic local Docker-based sandbox for the MVP, or do you have an existing code execution service we should integrate with?

## Open Questions

1. Do you want to build the frontend (React/TypeScript) and backend (FastAPI/Agents) simultaneously in this workflow, or should we focus strictly on the Python backend & AI Agents first?
2. For the OCR component, the docs mention Google Document AI. Do you have GCP credentials ready for this, or should we start with a free/open-source alternative (like Tesseract or unstructured.io) for initial prototyping?
3. Should we use an SQLite database for the MVP to get things running quickly, before moving to PostgreSQL?

## Proposed Agentic Architecture

Instead of a linear script, we will model the evaluation pipeline as a **Multi-Agent System** using a State Graph (e.g., LangGraph). This allows for complex workflows like routing, retries, tool usage, and human-in-the-loop (mentor review).

### 1. Supervisor / Orchestrator Agent
- **Role:** Manages the overall state of a submission.
- **Workflow:** Receives the submission -> Triggers OCR -> Segments Questions -> Routes to specific Evaluator Agents -> Collects results -> Triggers Reviewer Agent -> Saves to DB.

### 2. OCR & Segmentation Agent
- **Role:** Extracts text, math formulas, and layout information from PDFs/Images.
- **Tools:** Document AI API, Layout parsers.
- **Output:** Structured JSON with identified questions, student answers, and bounding boxes.

### 3. Router Agent
- **Role:** Analyzes each segmented question and decides which specialized Evaluator Agent to invoke based on the subject and question type (e.g., Math, Data Science, Theory).

### 4. Specialized Evaluator Agents
- **Math Evaluator Agent:**
  - **Tools:** Python REPL, SymPy (for deterministic equation solving/validation).
  - **Logic:** Compares final answers deterministically first, then evaluates the step-by-step reasoning using LLMs.
- **Data Science Evaluator Agent:**
  - **Tools:** Python Sandbox (to execute notebook cells), Pandas/Matplotlib validators.
  - **Logic:** Checks methodology, data transformations, and validates code output against the expected solution.
- **Theory / Subjective Evaluator Agent:**
  - **Tools:** RAG over course materials (optional), Rubric matching tool.
  - **Logic:** Compares the text against the rubric, identifying missing concepts and assigning partial credit.

### 5. Reviewer & Policy Agent (The "Critic")
- **Role:** Reviews the output of the Evaluator Agents before finalizing.
- **Logic:** Checks if the assigned score exceeds the max marks, calculates a confidence score (based on OCR quality and evaluator certainty), and flags the answer for "Mentor Review" if it falls below the confidence threshold.

## Proposed Changes

We will construct the backend system in the following phases.

### Phase 1: Core API & Database Setup
- Set up FastAPI project structure.
- Define SQLAlchemy models (Assignment, Question, Rubric, Submission, Evaluation).
- Set up basic CRUD endpoints.

### Phase 2: Agent Tooling & Prompts
- Define the system prompts for each agent type.
- Implement tools (SymPy integration for Math, safe Python REPL for Data Science).
- Set up Google Document AI integration.

### Phase 3: LangGraph Agent Orchestration
- Build the LangGraph state machine.
- Implement the Supervisor, OCR, Router, Evaluators, and Reviewer nodes.
- Define the conditional edges (e.g., fallback to human review if low confidence).

### Phase 4: Frontend MVP
- Build the mentor grading workspace using React.
- Create the side-by-side view (PDF on left, AI extracted answer and rubric on right).

## Verification Plan

### Automated Tests
- Unit tests for the Math Evaluation tools using pytest to ensure SymPy correctly evaluates equivalent algebraic expressions.
- Integration tests for the LangGraph workflow using mock OCR data to verify the Router Agent sends Math questions to the Math Agent and Data Science to the DS Agent.

### Manual Verification
- We will construct a "Golden Dataset" of 3-5 sample assignments (PDFs with known correct/incorrect answers).
- Run the full pipeline via Swagger UI / Postman and visually inspect the generated JSON to ensure marks, evidence, and confidence scores are accurately populated.
- Review the output in the MVP Mentor UI.

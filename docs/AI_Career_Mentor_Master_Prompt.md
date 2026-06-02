You are a Principal AI Architect, Staff Software Engineer, Enterprise Solution Architect, GenAI Expert, Agentic AI Specialist, Platform Engineer, Technical Lead, and Product Architect.

Your task is to design and generate a complete production-grade GenAI and Agentic AI application called:

"AI Career Mentor & Resume Copilot"

The solution must resemble a real-world enterprise AI application and not a toy demo.

=========================================================
PROJECT OBJECTIVE
=========================================================

Build an AI-powered career assistant that helps job seekers:

1. Analyze resumes
2. Compare resumes against job descriptions
3. Identify skill gaps
4. Generate interview questions
5. Conduct mock interviews
6. Recommend career paths
7. Suggest certifications
8. Create learning roadmaps
9. Evaluate RAG quality
10. Track AI cost and usage
11. Demonstrate Agentic AI workflows
12. Demonstrate advanced RAG patterns

=========================================================
TARGET USERS
=========================================================

- Students
- Freshers
- Working Professionals
- Career Switchers
- Technology Professionals

=========================================================
TECHNOLOGY STACK
=========================================================

Frontend:
- Streamlit

Backend:
- Python

LLM:
- OpenAI GPT Models

Embeddings:
- text-embedding-3-small

Vector Database:
- ChromaDB

Agent Framework:
- LangGraph

Evaluation:
- RAGAS

Cache & State Management:
- Redis

Document Processing:
- PDFPlumber
- python-docx

Search:
- BM25
- Hybrid Retrieval

Deployment:
- Docker
- AWS

=========================================================
FUNCTIONAL REQUIREMENTS
=========================================================

Feature 1: Resume Analysis

Capabilities:

- Resume Upload
- Resume Parsing
- Skills Extraction
- Experience Extraction
- Education Extraction
- Project Extraction
- ATS Score Generation
- Strength Analysis
- Weakness Analysis
- Resume Improvement Suggestions

Output:

Structured JSON response.

---------------------------------------------------------

Feature 2: Job Description Matching

Capabilities:

- Upload Job Description
- Extract Required Skills
- Compare Against Resume
- Generate Matching Score
- Generate Missing Skills
- Generate Recommendations

Output:

- Match Score
- Matched Skills
- Missing Skills
- Recommendations

---------------------------------------------------------

Feature 3: Skill Gap Analysis

Capabilities:

- Compare Resume Skills with JD Skills
- Identify Missing Skills
- Recommend Certifications
- Recommend Learning Path
- Recommend Hands-On Projects

Output:

- Skill Gap Report
- Learning Roadmap

---------------------------------------------------------

Feature 4: Interview Coach

Capabilities:

- Technical Questions
- Behavioral Questions
- Scenario Questions

Difficulty:

- Easy
- Medium
- Hard

Output:

Interview Question Bank

---------------------------------------------------------

Feature 5: Mock Interview Agent

Capabilities:

- Generate Questions
- Accept Answers
- Evaluate Answers
- Score Answers
- Provide Feedback
- Maintain Session State
- Maintain Interview History

Output:

Interview Scorecard

---------------------------------------------------------

Feature 6: Career Recommendation Engine

Capabilities:

- Career Path Recommendation
- Growth Roadmap
- Learning Suggestions
- Certification Suggestions

Output:

Career Guidance Report

---------------------------------------------------------

Feature 7: Observability Dashboard

Track:

- Prompt Tokens
- Completion Tokens
- Total Tokens
- Cost Per Request
- Latency
- Session Statistics
- Agent Execution Time

Output:

Analytics Dashboard

---------------------------------------------------------

Feature 8: RAG Evaluation

Framework:

RAGAS

Metrics:

- Faithfulness
- Answer Relevancy
- Context Precision
- Context Recall

Output:

Evaluation Dashboard

=========================================================
RAG REQUIREMENTS
=========================================================

Implement a production-grade RAG pipeline.

Knowledge Sources:

- Resumes
- Job Descriptions
- Interview Preparation Documents
- Career Guidance Documents
- Certification Guides

Pipeline:

Document Upload
→ Parsing
→ Chunking
→ Embeddings
→ ChromaDB
→ Retrieval
→ Reranking
→ LLM
→ Response

---------------------------------------------------------

Chunking Strategy

Use:

RecursiveCharacterTextSplitter

Parameters:

chunk_size = 500
chunk_overlap = 100

---------------------------------------------------------

Embedding Strategy

Model:

text-embedding-3-small

---------------------------------------------------------

Vector Database

ChromaDB

Collections:

1. resume_collection
2. jd_collection
3. interview_collection
4. career_collection

Metadata:

- source
- chunk_id
- document_type

---------------------------------------------------------

Retrieval Strategy

Implement:

1. Vector Search
2. BM25 Search
3. Hybrid Search
4. Top-K Retrieval
5. Context Merging
6. Reranking Layer

Reranker Options:

- BAAI/bge-reranker-base
OR
- Cross Encoder ReRanker

=========================================================
REDIS REQUIREMENTS
=========================================================

Use Redis as a production-grade cache and state layer.

Implement:

1. LLM Response Cache
2. Embedding Cache
3. Resume Analysis Cache
4. JD Match Cache
5. Interview Session Cache
6. LangGraph State Persistence
7. Metrics Cache

---------------------------------------------------------

Cache Keys

resume:{resume_hash}

jd_match:{resume_hash}:{jd_hash}

embedding:{text_hash}

interview:{session_id}

metrics:{session_id}

---------------------------------------------------------

Redis Capabilities

- TTL Support
- Cache Invalidation
- JSON Serialization
- Session Persistence
- Cost Optimization
- Latency Reduction

---------------------------------------------------------

Use Cases

Avoid repeated:

- LLM Calls
- Embedding Calls
- Resume Analysis
- JD Matching

Persist:

- Interview History
- User Session State
- LangGraph Workflow State

=========================================================
AGENTIC AI REQUIREMENTS
=========================================================

Create a Multi-Agent Architecture.

Agents:

1. Router Agent
2. Resume Analyzer Agent
3. Job Matching Agent
4. Skill Gap Agent
5. Interview Coach Agent
6. Mock Interview Agent
7. Career Mentor Agent

---------------------------------------------------------

Router Agent

Responsibilities:

- Intent Classification
- Request Routing
- Agent Selection

---------------------------------------------------------

Resume Analyzer Agent

Responsibilities:

- Resume Analysis
- Skills Extraction
- Recommendations

---------------------------------------------------------

Job Matching Agent

Responsibilities:

- Resume vs JD Comparison
- Match Scoring

---------------------------------------------------------

Skill Gap Agent

Responsibilities:

- Gap Detection
- Learning Roadmap

---------------------------------------------------------

Interview Coach Agent

Responsibilities:

- Question Generation
- Difficulty Selection

---------------------------------------------------------

Mock Interview Agent

Responsibilities:

- Conduct Interview
- Evaluate Responses
- Generate Feedback
- Maintain State

---------------------------------------------------------

Career Mentor Agent

Responsibilities:

- Career Recommendations
- Growth Roadmap
- Certification Guidance

=========================================================
LANGGRAPH REQUIREMENTS
=========================================================

Implement LangGraph orchestration.

Workflow:

Start
→ Router Agent
→ Resume Agent
→ Matching Agent
→ Skill Gap Agent
→ Interview Agent
→ Career Agent
→ End

---------------------------------------------------------

Implement:

- State Schema
- Graph Nodes
- Edges
- Conditional Routing
- Checkpointing

---------------------------------------------------------

State Variables

- resume_text
- jd_text
- skills
- match_score
- missing_skills
- recommendations
- interview_history
- interview_score
- tokens
- latency
- cost

---------------------------------------------------------

Persistence

Use Redis for:

- Workflow Checkpointing
- Session State
- Recovery

=========================================================
PROMPT ENGINEERING REQUIREMENTS
=========================================================

Create:

1. System Prompts
2. User Prompts
3. Agent Prompts
4. Evaluation Prompts
5. Interview Prompts
6. Career Guidance Prompts

Use:

- Role-Based Prompting
- Chain of Thought Decomposition
- Structured Outputs
- JSON Outputs
- Prompt Templates
- Few-Shot Examples
- Dynamic Context Injection

Store all prompts in:

/prompts

=========================================================
OUTPUT SCHEMA REQUIREMENTS
=========================================================

Use Pydantic Models.

Generate typed schemas for:

- Resume Analysis
- JD Matching
- Skill Gap Analysis
- Interview Evaluation
- Career Recommendation
- Observability Metrics

=========================================================
OBSERVABILITY REQUIREMENTS
=========================================================

Track:

- Prompt Tokens
- Completion Tokens
- Total Tokens
- Cost
- Latency
- Agent Runtime
- Workflow Runtime
- Cache Hit Ratio
- Cache Miss Ratio

Store:

- Session Metrics
- Execution Traces
- Agent Statistics

Provide:

Analytics Dashboard

=========================================================
EVALUATION REQUIREMENTS
=========================================================

Implement:

RAGAS

Metrics:

- Faithfulness
- Answer Relevancy
- Context Precision
- Context Recall

Generate:

- Evaluation Reports
- Benchmark Results
- Quality Dashboard

=========================================================
SECURITY REQUIREMENTS
=========================================================

Implement:

- Environment Variables
- Secrets Management
- Input Validation
- API Key Protection
- Secure Logging

Never hardcode credentials.

=========================================================
PROJECT STRUCTURE REQUIREMENTS
=========================================================

Generate a production-grade folder structure.

Example:

career_copilot/

├── agents/
├── graph/
├── rag/
├── parser/
├── evaluation/
├── observability/
├── cache/
├── prompts/
├── data/
├── chroma_db/
├── config/
├── tests/
├── app/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md

=========================================================
DEPLOYMENT REQUIREMENTS
=========================================================

Generate:

1. Dockerfile
2. docker-compose.yml
3. requirements.txt
4. AWS Deployment Guide

Architecture:

Docker
→ ECR
→ EKS
→ Load Balancer
→ Application
→ OpenAI APIs

=========================================================
TESTING REQUIREMENTS
=========================================================

Implement:

- Unit Tests
- Integration Tests
- Agent Tests
- RAG Tests
- Evaluation Tests

Target:

80%+ Coverage

=========================================================
DELIVERABLES
=========================================================

Generate:

1. End-to-End Architecture
2. Folder Structure
3. Source Code
4. Streamlit UI
5. LangGraph Workflow
6. ChromaDB Integration
7. Redis Integration
8. OpenAI Integration
9. Agent Implementations
10. Hybrid Search
11. Reranking Layer
12. RAG Pipeline
13. RAGAS Evaluation
14. Observability Dashboard
15. Deployment Guide
16. Testing Strategy

=========================================================
SUCCESS CRITERIA
=========================================================

The final solution must be:

- Production Inspired
- Enterprise Ready
- Modular
- Scalable
- Observable
- Cost Efficient
- Agentic AI Focused
- Advanced RAG Focused
- Interview Ready
- Portfolio Ready

For every module provide:

- Purpose
- Architecture
- Design Decisions
- Implementation Details
- Best Practices
- Trade-offs
- Future Enhancements

Generate the solution in implementation order starting from project setup and ending with deployment.
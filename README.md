# AI Interview & Career Agents 💼

![AI Agents](https://img.shields.io/badge/domain-Career%20Tech-green.svg)
![LangGraph](https://img.shields.io/badge/framework-LangGraph-orange.svg)
![Python](https://img.shields.io/badge/python-3.11+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## 📖 Project Overview
An advanced multi-agent system designed to automate the hiring lifecycle. From analyzing Job Descriptions (JD) to conducting interactive mock interviews and scoring candidates, this repository demonstrates how specialized AI agents can collaborate to solve human-resource challenges.

## 🚀 Problem Statement
Job seekers struggle with generic preparation, while recruiters are overwhelmed by resume volume. This project provides a two-sided solution: it helps candidates prepare with role-specific questions and helps recruiters score candidates based on data-driven JD matching.

## ✨ Features
- **JD Analyst**: Extracts core competencies and required skills from any job posting.
- **Experience Mapper**: Compares candidate resumes against JD requirements to find skill gaps.
- **Multi-Modal Interviewing**: Separate agents for Behavioral and Technical evaluation.
- **Brain Evaluator**: Aggregates all agent outputs into a final readiness score (0-100).

## 📂 Folder Structure
```text
AI-Interview-And-Career-Agents/
├── hr_interviewer/         # Multi-turn mock interview agent
├── resume_analyzer/        # Resume parsing and extraction
├── ats_checker/            # Applicant Tracking System simulation
├── jd_matcher/             # Semantic JD-Resume matching
├── technical_interviewer/   # Role-specific question generation
├── behavioral_interviewer/  # Soft-skill evaluation
├── candidate_scoring/      # Final report aggregation
├── requirements.txt
└── README.md
```

## 🏗️ Architecture
The system uses a **Parallel Evaluation Pattern**:
- **Input**: User pastes JD and Resume.
- **Analysis**: `JD Analyst` and `Experience Mapper` run first.
- **Interview**: `Technical` and `Behavioral` nodes generate questions based on the analysis.
- **Output**: `Brain Evaluator` compiles a comprehensive preparation report.

## 🔧 Setup
```bash
pip install -r requirements.txt
# Configure API keys in .env
python hr_interviewer/main.py
```

## 📜 License
MIT License.

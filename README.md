# Agentic AI Workflow for Patient Safety Data Analytics

## Project Overview
This project implements an Agentic AI workflow designed for patient safety applications. It processes multiple data types to detect safety signals and improve patient outcomes.

## Features
- **Multi-modal Data Processing**: Handles 7 distinct data types relevant to patient safety.
- **Agentic AI Workflow**: Utilizes autonomous agents to analyze data and identify risks.
- **GenAI Integration**: Leverages Large Language Models (LLMs) for natural language understanding and report generation.
- **Safety Signal Detection**: Aiming for high accuracy in identifying potential safety issues.

## Structure
- `data/`: Directory for storing raw and processed patient safety data.
- `src/`: Source code for the application.
  - `agents/`: Implementation of AI agents.
  - `analysis/`: Data analysis and processing modules.
- `notebooks/`: Jupyter notebooks for exploration and demonstration.

## Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the workflow:
   ```bash
   python src/main.py
   ```

## Technologies
- Python
- OpenAI API / LangChain (or similar)
- Pandas / NumPy for data manipulation

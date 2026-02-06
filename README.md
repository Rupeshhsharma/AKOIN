# PRA COREP Reporting Assistant (Prototype)

An LLM-assisted tool to help UK Banks submit COREP regulatory returns.

## Features
- **Regulatory Retrieval**: Retrieves relevant PRA Rulebook sections.
- **Data Mapping**: Maps natural language or scenario data to COREP templates.
- **Audit Log**: Explains which rules justify the data population.

## Setup
1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   streamlit run src/app.py
   ```

## Structure
- `src/`: Source code for the application.
- `data/`: Store regulatory texts and templates here.
- `docs/`: Project documentation.

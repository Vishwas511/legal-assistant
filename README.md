# Legal Research Assistant (DPDP Act)

Ask a question about India's Digital Personal Data Protection Act and get an answer with section citations. Every citation is checked against the Act's text, and the assistant refuses questions the Act does not cover.

## How it works
1.⁠ ⁠The Act is split into 44 sections (corpus/dpdp_sections.json).
2.⁠ ⁠Each section is converted to a vector (all-MiniLM-L6-v2).
3.⁠ ⁠A question is ranked against sections using vector similarity plus keyword match.
4.⁠ ⁠If the best score is below 0.7, it refuses to answer.
5.⁠ ⁠Otherwise the top 4 sections go to Gemini, which answers only from them with [Section N] citations.
6.⁠ ⁠Every cited section number is checked against the Act. Invented ones are flagged.

## Setup
    git clone https://github.com/Vishwas511/legal-assistant.git
    cd legal-assistant
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

Create a file named .env with your free Google AI Studio key:

    GOOGLE_API_KEY=your_key_here

## Run the web app
    uvicorn app:app --reload


Open http://127.0.0.1:8000 and ask a question.

## Run from the command line
    python answer.py what is consent

## Limits
Only the DPDP Act is loaded. Questions outside it are refused on purpose.

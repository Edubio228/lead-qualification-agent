# AI Lead Qualification Agent

An AI-powered conversational agent that qualifies sales leads through natural dialogue, extracts structured data, and scores them automatically — built with LangChain and the OpenAI API.

---

## What it does

- Conducts a natural qualifying conversation with potential leads
- Manages conversation state using LangChain's `ConversationBufferMemory`
- Extracts structured fields: name, company, problem, budget, timeline, role
- Scores each lead as **Hot**, **Warm**, or **Cold** using `StructuredOutputParser`
- Saves lead summaries to `leads.json` for CRM or downstream workflows

---

## Workflow

1. User starts the intake conversation
2. AI agent asks qualifying questions (one at a time, conversationally)
3. User responses are analyzed and held in memory
4. System extracts structured data and generates a lead score
5. Lead summary is saved to `leads.json`

---

## System architecture

| Layer | Component | Description |
|---|---|---|
| User interface | CLI (`main.py`) | Handles the intake conversation |
| Agent workflow | `ConversationChain` + `ConversationBufferMemory` | Agent reasoning and state management built with LangChain |
| Processing | `StructuredOutputParser` + `ResponseSchema` | Structured output generation and validation |
| Storage | `leads.json` | Saved lead records for CRM or internal dashboard |

---

## Tech stack

- Python
- LangChain (`ConversationChain`, `ConversationBufferMemory`, `StructuredOutputParser`)
- LangChain-OpenAI (`ChatOpenAI` — `gpt-4o-mini`)
- python-dotenv

---

## Project structure

```
lead-qualification-agent/
│
├── main.py          # Entry point — runs the full pipeline
├── agent.py         # LangChain conversation chain
├── extractor.py     # Structured data extraction + lead scoring
├── storage.py       # Saves lead records to leads.json
├── prompts.py       # System prompts for agent and extractor
├── leads.json       # Auto-created on first run
├── requirements.txt
└── README.md
```

---

## How to run

**1. Clone the repo**
```bash
git clone https://github.com/YOUR_USERNAME/lead-qualification-agent.git
cd lead-qualification-agent
```

**2. Add your OpenAI API key**

Create a `.env` file in the root:
```
OPENAI_API_KEY=your_key_here
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Run the agent**
```bash
python main.py
```

---

## Sample output

After the conversation ends, the agent extracts and saves a record like this:

```json
{
  "name": "Emmanuel",
  "company": "TechCorp Lagos",
  "problem": "Manual lead tracking is too slow and inconsistent",
  "budget": "$500/month",
  "timeline": "Within 30 days",
  "role": "Founder",
  "score": "Hot",
  "timestamp": "2026-03-17T10:45:00"
}
```

---

## Scoring logic

| Score | Criteria |
|---|---|
| Hot | Has budget, urgent timeline, and is a decision-maker |
| Warm | Has some info but missing 1–2 key fields |
| Cold | Vague responses, no budget, no urgency, not a decision-maker |

---

## Design decisions

**Two-agent architecture** — the conversation agent and the extraction agent are separate LLM calls with separate prompts. This keeps each step focused and makes the system easier to debug and extend.

**LangChain memory** — using `ConversationBufferMemory` means the agent always has full context of the conversation without manually tracking a message list.

**StructuredOutputParser** — enforces a consistent JSON schema on every extraction run, reducing parsing errors compared to free-form prompting.
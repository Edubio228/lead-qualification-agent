# This file contains the logic for extracting structured lead information from conversation transcripts.

import json
from langchain_openai import ChatOpenAI
from langchain.output_parsers import ResponseSchema, StructuredOutputParser
from langchain.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

def extract_lead_data(memory) -> dict:
    """Extract structured lead info from LangChain conversation memory."""

    # Build transcript from memory messages
    transcript = ""
    for message in memory.chat_memory.messages:
        role = "Lead" if message.type == "human" else "Agent"
        transcript += f"{role}: {message.content}\n"

    # Define the fields we want to extract
    schemas = [
        ResponseSchema(name="name", description="The lead's full name, or null"),
        ResponseSchema(name="company", description="Their company name, or null"),
        ResponseSchema(name="problem", description="The problem they are trying to solve, or null"),
        ResponseSchema(name="budget", description="Their budget, or null"),
        ResponseSchema(name="timeline", description="Their timeline or urgency, or null"),
        ResponseSchema(name="role", description="Their job role or decision-making authority, or null"),
        ResponseSchema(name="score", description="Lead score: Hot, Warm, or Cold based on budget, urgency, and authority"),
    ]

    parser = StructuredOutputParser.from_response_schemas(schemas)
    format_instructions = parser.get_format_instructions()

    prompt = ChatPromptTemplate.from_template(
        """You are a data extraction assistant.
        
Given this conversation transcript, extract the lead information.
{format_instructions}

Transcript:
{transcript}

Scoring rules:
- Hot: has budget, urgent timeline, is a decision-maker
- Warm: some info but missing 1-2 key fields  
- Cold: vague, no budget, no urgency, not a decision-maker
"""
    )

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

    chain = prompt | llm | parser

    try:
        lead_data = chain.invoke({
            "format_instructions": format_instructions,
            "transcript": transcript
        })
    except Exception as e:
        print(f"Parsing error: {e}")
        lead_data = {"error": str(e), "score": "Unknown"}

    return lead_data
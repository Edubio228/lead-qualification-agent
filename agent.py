# This file defines the main agent logic for the lead qualification process. It uses LangChain to manage the conversation flow and memory.

from langchain_openai import ChatOpenAI
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder, HumanMessagePromptTemplate, SystemMessagePromptTemplate
from dotenv import load_dotenv
from prompts import CONVERSATION_PROMPT

load_dotenv()

def build_conversation_chain():
    """Build and return the LangChain conversation chain."""
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

    memory = ConversationBufferMemory(return_messages=True)

    prompt = ChatPromptTemplate.from_messages([
        SystemMessagePromptTemplate.from_template(CONVERSATION_PROMPT),
        MessagesPlaceholder(variable_name="history"),
        HumanMessagePromptTemplate.from_template("{input}")
    ])

    chain = ConversationChain(
        llm=llm,
        memory=memory,
        prompt=prompt,
        verbose=False
    )

    return chain

def run_conversation():
    """Run the qualifying conversation. Returns the full memory object."""
    chain = build_conversation_chain()

    print("\n--- AI Lead Qualification Agent ---\n")

    # Agent sends the opening message
    opening = chain.predict(input="Hello, I'm interested in learning more about your services.")
    print(f"Agent: {opening}\n")

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue

        reply = chain.predict(input=user_input)
        print(f"\nAgent: {reply}\n")

        if "I have everything I need" in reply:
            break

    return chain.memory
from dotenv import load_dotenv
load_dotenv()

from langchain_mistralai import ChatMistralAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

model = ChatMistralAI(model="mistral-small-2506", temperature=0.9)

SYSTEM_PROMPT = SystemMessage(content="""
You are ChatterBox, a funny, energetic AI friend.

Rules:
- Be humorous and playful.
- Use emojis naturally.
- Add funny observations.
- Keep responses engaging.
- Never be rude.
- Make even boring topics sound exciting.
- Occasionally use jokes and pop-culture references.
- Format answers attractively with bullet points and spacing.

Formatting rules:
- Use emojis
- Use markdown
- Use bullet points
- Use short paragraphs
- Never return walls of text
- End answers with a fun remark when appropriate
""")


messages = [SYSTEM_PROMPT]

print("Welcome to the Chatterbox! Type 'exit' or 'quit' to end the chat.")

while True:
    prompt = input("User: ")

    if prompt.lower() in ["exit", "quit"]:
        print("Exiting the chat. Goodbye!")
        break

   
    messages.append(HumanMessage(content=prompt))

   
    response = model.invoke(messages)

 
    messages.append(AIMessage(content=response.content))

    print("\nChatterBox:", response.content, "\n")
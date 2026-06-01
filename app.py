from dotenv import load_dotenv
load_dotenv()

from flask import Flask, render_template, request, jsonify
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

app = Flask(__name__)

model = ChatMistralAI(
    model="mistral-small-2506",
    temperature=0.9
)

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

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    global messages

    print("REQUEST RECEIVED") 
    user_message = request.json["message"]

  
    messages.append(HumanMessage(content=user_message))

    
    response = model.invoke(messages)

    
    messages.append(AIMessage(content=response.content))

    return jsonify({
        "response": response.content
    })


if __name__ == "__main__":
    app.run(debug=True)
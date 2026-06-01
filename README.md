# 🤖 ChatterBox AI Chatbot (Flask + UI Version)

Welcome to **ChatterBox**, a fun, energetic, and humorous AI chatbot powered by **Mistral AI + LangChain**, now with a **Flask web UI** 😄✨

It feels like chatting with a lively AI friend right inside your browser!

---

## 🚀 Features

- 🌐 Web-based chat UI using Flask
- 🧠 Powered by `mistral-small-2506`
- 💬 Maintains conversation memory
- 😄 Fun, playful, emoji-rich responses
- 🎭 Personality-driven system prompt
- ⚡ Fast API-based backend (`/chat`)
- 📝 Clean JSON communication between frontend & backend
- 🔁 Continuous conversation flow

---

## 🛠️ Tech Stack

- Python 3.10+
- Flask
- LangChain
- Mistral AI
- langchain_mistralai
- python-dotenv
- HTML (frontend UI)

---

## 📁 Project Structure

```
chatterbox-ai/
│
├── app.py
├── .env
├── requirements.txt
├── templates/
│   └── index.html
└── README.md
```

---

## 📦 Installation

### 1. Clone the repository
```bash
git clone <code repo>
cd chatterbox-ai
```

---

### 2. Create virtual environment (recommended)
```bash
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

---

### 3. Install dependencies
```bash
pip install flask langchain langchain-mistralai python-dotenv
```

---

## 🔐 Environment Variables

Create a `.env` file in the root directory:

```
MISTRAL_API_KEY=your_api_key_here
```

---

## ▶️ Run the Application

```bash
python app.py
```

Then open in your browser:

```
http://127.0.0.1:5000/
```

---

## 💬 How It Works

### Backend Flow

- Flask server runs the app
- `/` route loads the UI (`index.html`)
- `/chat` receives user messages via POST request
- LangChain model processes messages
- AI response is returned as JSON

---

### Message Flow

1. User types message in UI
2. Frontend sends request to `/chat`
3. Backend appends message to history
4. Mistral AI generates response
5. Response is sent back to UI
6. Chat updates dynamically

---

## 🧠 System Prompt Personality

ChatterBox is designed to:

- Be funny 😄
- Use emojis 🎉
- Stay energetic ⚡
- Avoid boring responses 🚫
- Use markdown formatting ✨
- Keep conversations lively 🔥
- End replies with fun remarks 😎

---

## 🔌 API Endpoint

### POST `/chat`

Request:
```json
{
  "message": "Hello"
}
```

Response:
```json
{
  "response": "Heyyy 😄🔥 What’s up? Ready to chat!"
}
```

---

## 🖥️ UI Requirement

Make sure you have:

```
templates/index.html
```

This file contains the frontend chat interface.

---

## 🚪 Stop Server

Press:

```
CTRL + C
```

---

## 📜 License

This project is open-source and free to use under the MIT License.

---

## 🎉 Final Result

You get a fully working:

- 🌐 Chat web app
- 🤖 AI-powered assistant
- 😄 Fun personality chatbot
- ⚡ Real-time responses

---

## 🚀 Enjoy Chatting!

ChatterBox is ready to make your day more fun, one message at a time 😄✨
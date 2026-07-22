# 🌙 Luna AI Voice Assistant

![Python](https://img.shields.io/badge/Python-3.13-blue?style=for-the-badge&logo=python)
![Gemini AI](https://img.shields.io/badge/Google-Gemini%202.5%20Flash-orange?style=for-the-badge&logo=google)



---

## 📖 Overview

**Luna AI Voice Assistant** is an intelligent voice-enabled virtual assistant developed using **Python** and **Google Gemini AI**. It enables users to interact naturally through voice commands by converting speech into text, generating AI-powered responses, and speaking them back using text-to-speech technology.

The assistant listens for the wake word **"Luna"**, processes user queries, generates contextual responses using the **Gemini 2.5 Flash API**, and stores conversation history for a personalized experience.

---

## ✨ Features

- 🎙️ Voice-controlled AI assistant
- 🌙 Wake word detection ("Luna")
- 🤖 AI-powered conversations using Google Gemini
- 🗣️ Speech-to-Text conversion
- 🔊 Text-to-Speech responses
- 💬 Conversation memory with chat history
- ⚡ Multi-threaded response handling
- 📂 Modular project architecture
- 🚪 Exit commands (`exit`, `quit`, `bye`)
- 📜 Local chat history storage in JSON

---

## 🛠️ Tech Stack

| Category | Technology |
|----------|------------|
| Programming Language | Python 3.13 |
| AI Model | Google Gemini 2.5 Flash |
| Speech Recognition | SpeechRecognition |
| Text-to-Speech | pyttsx3 |
| Data Storage | JSON |
| Environment Variables | python-dotenv |
| Concurrency | Threading |
| IDE | Visual Studio Code |

---

## 📂 Project Structure

```text
Luna-AI-Assistant/
│
├── main.py                 # Entry point of the application
├── voice.py                # Speech Recognition & Text-to-Speech
├── gemini_chat.py          # Gemini AI integration
├── commands.py             # Handles assistant commands
├── chat_memory.py          # Saves and loads chat history
├── config.py               # Configuration settings
│
├── logs/
│   └── chat_history.json   # Conversation history
│
├── .env                    # API Key
├── requirements.txt
└── README.md
```

---

## 🚀 How It Works

```text
Start Application
        │
        ▼
Initialize Voice Assistant
        │
        ▼
Listen for Wake Word ("Luna")
        │
        ▼
Convert Speech to Text
        │
        ▼
Send Query to Gemini AI
        │
        ▼
Receive AI Response
        │
        ▼
Convert Text to Speech
        │
        ▼
Speak Response
        │
        ▼
Save Conversation History
```

---

## 📦 Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/yourusername/Luna-AI-Assistant.git
```

### 2️⃣ Navigate to the Project

```bash
cd Luna-AI-Assistant
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Configure API Key

Create a `.env` file and add your Gemini API Key.

```env
GEMINI_API_KEY=YOUR_API_KEY
```

### 5️⃣ Run the Project

```bash
python main.py
```

---

## 💻 Example Interaction

```text
👤 User:
Luna, what is Artificial Intelligence?

🤖 Luna:
Artificial Intelligence is the simulation of human intelligence
in machines that can learn, reason, and solve problems.
```

---

## 📈 Future Improvements

- 🌦️ Weather Information
- 📰 News Updates
- 📧 Email Automation
- 📅 Calendar Integration
- ⏰ Reminder & Alarm System
- 🌐 Web Search Support
- 📁 File Management
- 💻 Application Launcher
- 🌍 Multi-language Support
- 🖥️ GUI using CustomTkinter

---

## 🎯 Skills Demonstrated

- Python Programming
- Object-Oriented Programming (OOP)
- API Integration
- Artificial Intelligence
- Speech Recognition
- Text-to-Speech
- JSON File Handling
- Multithreading
- Modular Software Development

---

## 👩‍💻 Author

**Nikita Ware**

🎓 M.Sc. Computer Science Student  
💻 Python Developer | Backend Enthusiast

---

## ⭐ Support

If you found this project useful, consider giving it a **⭐ Star** on GitHub!

```


- ✅ Skills section

It will give your repository a polished, recruiter-friendly appearance.

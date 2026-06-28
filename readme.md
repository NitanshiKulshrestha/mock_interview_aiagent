#  Mock Interview AI Agent

An AI-powered mock interview assistant that simulates real interview conversations using voice input and AI-generated responses. The application evaluates user answers, maintains conversation context, and provides personalized interview feedback with a final performance summary.

---

##  Features

*  Voice-based interview interaction
*  AI-generated interview questions
*  Context-aware conversation
*  Real-time response evaluation
*  Final interview summary and feedback
*  Natural conversational flow
*  Fast and interactive user experience

---

##  Tech Stack
- **Language:** Python 3
- **AI Model:** OpenAI GPT
- **Speech Recognition:** SpeechRecognition
- **Text-to-Speech:** pyttsx3
- **Audio Processing:** PyAudio
- **Environment Variables:** python-dotenv
- **Data Storage:** JSON

---

##  Project Structure

```
mock_interview_aiagent/
│
├── main.py             # Main application logic
├── questions.json      # Stores interview questions
├── README.md           # Project documentation
└── .idea/              # IDE configuration files
```

*(Modify the structure if your project files are different.)*

---

##  Installation

Clone the repository

```bash
git clone https://github.com/NitanshiKulshrestha/mock_interview_aiagent.git
```

Navigate to the project folder

```bash
cd MockInterview_aiagent
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file and add your API key

```env
OPENAI_API_KEY=your_api_key_here
```

Run the application

```bash
python main.py
```

---

##  How It Works

1. The AI greets the user.
2. The interview begins with role-specific questions.
3. The user answers using their voice.
4. Speech is converted to text.
5. GPT evaluates the response and asks the next question.
6. The conversation continues naturally.
7. At the end, the AI generates a detailed performance summary highlighting strengths, weaknesses, and improvement suggestions.

---

##  Future Improvements

* Resume-based interview customization
* Multiple interview domains
* Difficulty selection
* Performance scoring dashboard
* Interview history
* Export feedback as PDF

---



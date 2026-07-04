import json
from google import genai
import speech_recognition as sr
from gtts import gTTS
from playsound import playsound
import os
from dotenv import load_dotenv
load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def load_questions():
    with open("questions.json", "r") as file:
        questions = json.load(file)
    return questions

def evaluate_answer(question, ideal_answer, user_answer):
    prompt= f"""
    You are experienced interviewer.
    Interview Question:
    {question}
    Ideal Answer:
    {ideal_answer}
    Candidate Answer:
    {user_answer}
    Evaluate candidate's answer.
    Return ONLY a valid JSON object in the following format.
    Do not include markdown, code fences, or any extra text.

{{
  "score": 0,
  "missing_points": [],
  "suggestions": []
}}
    """
    response=client.models.generate_content(model="gemini-2.5-flash",contents=prompt)
    feedback=json.loads(response.text)
    return feedback

def speech_to_text():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print(" Speak your answer...")
        recognizer.adjust_for_ambient_noise(source)
        recognizer.pause_threshold = 2
        try:
            audio = recognizer.listen(
                source,
                timeout=10,
                phrase_time_limit=45
            )
        except sr.WaitTimeoutError:
            return ""


    try:
        text = recognizer.recognize_google(audio)
        print("You said:", text)
        return text

    except sr.UnknownValueError:
        return ""

    except sr.RequestError:
        return ""

def speak(text):
    tts=gTTS(text=text, lang="en")
    filename = "voice.mp3"

    tts.save(filename)
    playsound(filename)
    os.remove(filename)

def user_response():
    total_score=0
    all_feedback = []

    for q in questions:
        print("\nQuestion:", q["Question"])
        speak(q["Question"])
        answer = speech_to_text()
        if answer == "":
            speak("I could not understand your response. Please answer the question again.")
            speak(q["Question"])

            answer = speech_to_text()

        if answer == "":
            speak("No response detected again. Moving to the next question.")
            continue
        speak("Thankyou for your answer")
        print("Given answer:", answer)
        feedback = evaluate_answer(q["Question"], q["ideal_answer"], answer)
        all_feedback.append({"question": q["Question"],"feedback": feedback})
        total_score += feedback["score"]
    if len(all_feedback) == 0:
        print("No answers were evaluated.")
        speak("No answers were evaluated.")
        return

    average_score = total_score / len(all_feedback)

    print("Average Score:", average_score)
    summary = interview_summary(all_feedback, average_score)

    print(summary)

    speak(f"Your average score is {average_score:.1f} out of 10.")
    speak(summary)

def interview_summary(all_feedback, average_score):
    prompt2 = f"""
    You are an experienced HR interviewer.

    The candidate has completed the interview.

    Average Score: {average_score:.1f}/10

    Question-wise Feedback:

    {all_feedback}

    Based on this information, write a short interview summary.

    Mention:
    1. Overall performance.
    2. Biggest strengths.
    3. Biggest weaknesses.
    4. Final advice.

    Keep it under 100 words.
    Speak directly to the candidate.
    """
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt2
    )
    summary = response.text
    return summary



questions = load_questions()
user_response()


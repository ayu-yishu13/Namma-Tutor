# backend/tools.py

import os
from dotenv import load_dotenv
from google import genai

# Load ENV first
load_dotenv("C:/Users/HP/OneDrive/Desktop/namma -tutor/backend/.env")

API_KEY = os.getenv("GEMINI_API_KEY")
print("Loaded API Key:", API_KEY)

# Create client only after loading key
client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-2.5-flash"

# 💬 Prompt templates by language
PROMPTS = {
    "english": {
        "outline": 'Create 4 very simple learning steps for topic "{topic}" in English. Each under 10 words as bullet points.',
        "explain": 'Explain "{topic}" to a {level} student in English using 3–5 bullet points with one daily life example.',
        "quiz": 'Generate 3 MCQs for "{topic}" in English for a {level} student. Show Correct: a/b/c/d.',
        "evaluation": """Topic: {topic}
Correct: {correct}
Student: {student}
1) First, say ONLY "Correct" or "Wrong".
2) If wrong → explain again in simple English (4–5 lines)."""
    },
    "hindi": {
        "outline": 'Topic "{topic}" के 4 सरल स्टेप्स बुलेट पॉइंट्स में लिखें। हर स्टेप 10 शब्दों से कम।',
        "explain": '"{topic}" को {level} छात्र के लिए बहुत सरल हिंदी में 3–5 बिंदुओं में समझाएँ। एक रोज़मर्रा का उदाहरण भी दें।',
        "quiz": 'Topic "{topic}" पर {level} छात्र के लिए हिंदी में 3 MCQs दें। अंत में Correct: a/b/c/d लिखें।',
        "evaluation": """विषय: {topic}
सही उत्तर: {correct}
विद्यार्थी का उत्तर: {student}
1) पहले सिर्फ यह कहें: "सही है" या "गलत है"
2) अगर गलत → 4–5 सरल लाइनों में समझाएँ"""
    },
    "kannada": {
        "outline": 'Topic "{topic}" ge 4 simple steps Kannada dalli bullet points alli kodi.',
        "explain": '"{topic}" anna {level} student ge 3–5 bullet points alli explain madi. Ondu daily life example koodi.',
        "quiz": 'Topic "{topic}" ge {level} student ge Kannada dalli 3 MCQs kodi. Last alli Correct: a/b/c/d kodi.',
        "evaluation": """Topic: {topic}
Correct: {correct}
Student: {student}
Modalu "Sari ide" athava "Tappide" antha heli.
Wrong andre — 4–5 lines simple Kannada explain kodi."""
    }
}


def _prompt(language: str, key: str):
    # Default Kannada if unknown language
    return PROMPTS.get(language, PROMPTS["kannada"])[key]


# =======================
# AI Tool Functions
# =======================

def get_topic_outline(topic: str, language: str):
    prompt = _prompt(language, "outline").format(topic=topic)

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )
    text = response.text.strip()
    steps = [line.lstrip("-• ").strip() for line in text.split("\n") if line.strip()]
    return steps[:4]


def generate_explanation(topic: str, level: str, language: str):
    prompt = _prompt(language, "explain").format(topic=topic, level=level)

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )
    return response.text.strip()


def generate_quiz(topic: str, level: str, language: str):
    prompt = _prompt(language, "quiz").format(topic=topic, level=level)

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )
    return response.text.strip()


def evaluate_answer(topic: str, correct: str, student: str, language: str):
    prompt = _prompt(language, "evaluation").format(
        topic=topic,
        correct=correct,
        student=student
    )

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )
    return response.text.strip()

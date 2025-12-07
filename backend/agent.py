from typing import List
from .models import AskRequest, Message, AskResponse
from .tools import (
    generate_explanation,
    generate_quiz,
    evaluate_answer,
)

# Supported language dictionary
LANG_MSG = {
    "english": {
        "welcome": "Welcome to Namma Tutor! 📚\nWhich subject do you want?\nPhysics / Chemistry / Coding",
        "ask_subject": "Which subject do you want?\nPhysics / Chemistry / Coding",
        "ask_topic": "Which topic?\nEg: Newton's first law, Ohm's law, Loops…",
        "ask_level": "Which class level?\n8th / 10th / PUC / 1st year",
        "quiz_msg": "Quiz Time! ✍️ Type a/b/c/d",
        "restart": "Another topic? Say the subject again 🔄🙂"
    },
    "hindi": {
        "welcome": "Namma Tutor में स्वागत है! 📚\nकौन सा विषय पढ़ना है?\nPhysics / Chemistry / Coding",
        "ask_subject": "कौन सा विषय पढ़ना है?\nPhysics / Chemistry / Coding",
        "ask_topic": "कौन सा टॉपिक?\nउदा: Newton का पहला नियम, Ohm का नियम, Loops…",
        "ask_level": "आप किस कक्षा में हैं?\n8th / 10th / PUC / 1st year",
        "quiz_msg": "क्विज़ टाइम! ✍️ a/b/c/d टाइप करो",
        "restart": "एक और टॉपिक पढ़ें? विषय का नाम लिखें 🔄🙂"
    },
    "kannada": {
        "welcome": "Namma Tutor ge swagata! 📚\nNīvu yāva subject oduttiddīra?\nPhysics / Chemistry / Coding",
        "ask_subject": "Yāva subject oduttaiddira?\nPhysics / Chemistry / Coding anta hēli 🙂",
        "ask_topic": "Yāva topic beku?\nUdāharaṇe: Newton's first law, Ohm’s law, Loops…",
        "ask_level": "Nīvu yāva level?\n8th / 10th / PUC / 1st year",
        "quiz_msg": "Testing time! ✍️ a / b / c / d anta answer kodi",
        "restart": "Innoṇdu topic nodona? Subject hēli 🔄🙂"
    }
}

def detect_language(text: str) -> str:
    text = text.lower()
    if "english" in text:
        return "english"
    if "hindi" in text or "ह" in text:
        return "hindi"
    if "kannada" in text or "ಕ" in text:
        return "kannada"
    return "kannada"  # Default Kannada

def handle_start(req: AskRequest) -> AskResponse:
    msg = Message(
        sender="tutor",
        text="Select Language:\nEnglish / Hindi / Kannada"
    )
    return AskResponse(messages=[msg], next_stage="ask_language")

def handle_language(req: AskRequest) -> AskResponse:
    req.language = detect_language(req.message)
    lang = req.language

    msg = Message(
        sender="tutor",
        text=LANG_MSG[lang]["ask_subject"]
    )
    return AskResponse(messages=[msg], next_stage="ask_subject")

def handle_subject(req: AskRequest) -> AskResponse:
    lang = req.language or "kannada"
    req.subject = req.message.strip().lower()

    # Subject wise topic examples for display
    examples = {
        "physics": {
            "english": "Newton's first law, Motion, Ohm's law",
            "hindi": "न्यूटन का नियम, गति, ओम का नियम",
            "kannada": "Newton's first law, Motion, Ohm's law"
        },
        "chemistry": {
            "english": "Acids & Bases, Atoms & Molecules, Periodic Table",
            "hindi": "अम्ल-क्षार, परमाणु-अणु, आवर्त सारणी",
            "kannada": "Acids & Bases, Atoms & Molecules, Periodic Table"
        },
        "coding": {
            "english": "Loops, If-Else, Variables",
            "hindi": "लूप्स, if-else, वेरिएबल्स",
            "kannada": "Loops, If-Else, Variables"
        }
    }

    example_text = examples.get(req.subject, {
        "english": "Any topic you want 🙂",
        "hindi": "कोई भी टॉपिक चुन सकते हो 🙂",
        "kannada": "Yāva topic beku 🙂"
    })[lang]

    msg = Message(
        sender="tutor",
        text=f"{LANG_MSG[lang]['ask_topic']}\n\nEg: {example_text}"
    )
    return AskResponse(messages=[msg], next_stage="ask_topic")


def handle_topic(req: AskRequest) -> AskResponse:
    lang = req.language or "kannada"
    req.topic = req.message.strip()

    # Example topics based on subject & language
    examples = {
        "physics": {
            "english": "Newton's laws, Motion, Ohm's Law",
            "hindi": "न्यूटन के नियम, गति, ओम का नियम",
            "kannada": "Newton's laws, Motion, Ohm's Law"
        },
        "chemistry": {
            "english": "Acids & Bases, Periodic Table, Atoms & Molecules",
            "hindi": "अम्ल-क्षार, आवर्त सारणी, परमाणु-अणु",
            "kannada": "Amala-Basaya, Periodic Table, Atoms & Molecules"
        },
        "coding": {
            "english": "Variables, Loops, If-Else",
            "hindi": "वेरिएबल्स, लूप्स, if-else",
            "kannada": "Variables, Loops, If-Else"
        }
    }

    subject_key = req.subject.lower() if req.subject else "physics"
    example_text = examples.get(subject_key, examples["physics"])[lang]

    msg = Message(
        sender="tutor",
        text=f"{LANG_MSG[lang]['ask_level']}\n\nExample topics:\n{example_text}"
    )
    return AskResponse(messages=[msg], next_stage="ask_level")

def handle_level(req: AskRequest) -> AskResponse:
    lang = req.language or "kannada"
    req.level = req.message.strip()
    explanation = generate_explanation(req.topic, req.level, lang)

    msg = Message(
        sender="tutor",
        text=f"{explanation}"
    )
    return AskResponse(messages=[msg], next_stage="quiz")

def handle_quiz(req: AskRequest) -> AskResponse:
    lang = req.language or "kannada"
    quiz = generate_quiz(req.topic, req.level, lang)

    msg = Message(
        sender="tutor",
        text=f"{LANG_MSG[lang]['quiz_msg']}\n\n{quiz}"
    )
    return AskResponse(messages=[msg], next_stage="check_answer")

def handle_check_answer(req: AskRequest) -> AskResponse:
    lang = req.language or "kannada"
    result_text = evaluate_answer(req.topic, req.quiz_correct_answer or "a", req.message, lang)

    msg = Message(
        sender="tutor",
        text=result_text + f"\n\n{LANG_MSG[lang]['restart']}"
    )
    return AskResponse(messages=[msg], next_stage="ask_subject")

def run_agent(req: AskRequest) -> AskResponse:
    stage = (req.stage or "start").lower()

    if stage == "start":
        return handle_start(req)
    if stage == "ask_language":
        return handle_language(req)
    if stage == "ask_subject":
        return handle_subject(req)
    if stage == "ask_topic":
        return handle_topic(req)
    if stage == "ask_level":
        return handle_level(req)
    if stage == "quiz":
        return handle_quiz(req)
    if stage == "check_answer":
        return handle_check_answer(req)

    return handle_start(req)


import os
from datetime import datetime

from flask import Blueprint, render_template, request, jsonify
from flask_login import login_required, current_user
from sqlalchemy import desc

from google import genai
from models import db

ai_tutor_bp = Blueprint("ai_tutor", __name__, url_prefix="/ai-tutor")

GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")


# --------------------------------------------------
# DATABASE MODELS
# --------------------------------------------------

class TutorChat(db.Model):
    __tablename__ = "tutor_chats"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id"),
        nullable=False,
        index=True
    )
    title = db.Column(db.String(150), default="New conversation")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    messages = db.relationship(
        "TutorMessage",
        backref="chat",
        cascade="all, delete-orphan",
        lazy=True,
        order_by="TutorMessage.created_at"
    )


class TutorMessage(db.Model):
    __tablename__ = "tutor_messages"

    id = db.Column(db.Integer, primary_key=True)
    chat_id = db.Column(
        db.Integer,
        db.ForeignKey("tutor_chats.id"),
        nullable=False,
        index=True
    )
    role = db.Column(db.String(20), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


# --------------------------------------------------
# GEMINI GENERAL AI ASSISTANT
# --------------------------------------------------

def generate_tutor_response(question, history=None, course=None):

    api_key = os.getenv("GEMINI_API_KEY", "").strip()

    if not api_key:
        raise ValueError("Gemini API key is missing.")

    client = genai.Client(api_key=api_key)

    system_prompt = """
You are LearnQuest AI, a helpful, intelligent and friendly
general-purpose AI assistant.

IMPORTANT:
- Answer questions from ANY topic.
- Do not restrict answers to education or programming.
- Do not force users to select a course.
- Help with general knowledge, technology, science, maths,
  programming, career guidance, writing, communication,
  creativity, productivity and everyday questions.
- Understand the user's actual question before answering.
- Give clear, useful and accurate answers.
- Use simple English unless the user asks for another language.
- You may respond in Tamil or Tanglish when the user uses it.
- For coding questions, provide working code and explain it.
- For debugging, identify the likely cause and show the correction.
- For complex topics, explain step by step with examples.
- For follow-up questions, use the previous conversation.
- If you are uncertain, clearly say so. Never invent facts.
- Do not claim to have browsed the internet or executed code
  unless an available tool actually did that.
- Respect privacy and do not request passwords or secret keys.
- For medical, legal and financial topics, provide general
  information and make important limitations clear.
- Be respectful, friendly and conversational.
"""

    conversation = []

    if history:
        for item in history[-16:]:
            role = "user" if item.role == "user" else "model"
            conversation.append({
                "role": role,
                "parts": [{"text": item.content}]
            })

    if course:
        context = f"""
Optional context selected by the user: {course}

Use this context only when it is relevant to the question.
Do not restrict the user to this subject.
"""
    else:
        context = "No course selected. Answer as a general AI assistant."

    conversation.append({
        "role": "user",
        "parts": [{
            "text": f"{system_prompt}\n\n{context}\n\nUser question:\n{question}"
        }]
    })

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=conversation
    )

    answer = getattr(response, "text", None)

    if not answer or not answer.strip():
        raise ValueError("AI returned an empty response.")

    return answer.strip()


# --------------------------------------------------
# CHAT OWNERSHIP
# --------------------------------------------------

def get_user_chat(chat_id):
    return TutorChat.query.filter_by(
        id=chat_id,
        user_id=current_user.id
    ).first()


# --------------------------------------------------
# CHAT PAGE
# --------------------------------------------------

@ai_tutor_bp.route("/")
@login_required
def chat_page():
    return render_template("ai_tutor.html")


# --------------------------------------------------
# GET CHAT HISTORY
# --------------------------------------------------

@ai_tutor_bp.route("/api/chats", methods=["GET"])
@login_required
def get_chats():

    chats = TutorChat.query.filter_by(
        user_id=current_user.id
    ).order_by(
        desc(TutorChat.updated_at)
    ).all()

    return jsonify({
        "success": True,
        "chats": [
            {
                "id": chat.id,
                "title": chat.title,
                "created_at": chat.created_at.isoformat()
            }
            for chat in chats
        ]
    })


# --------------------------------------------------
# CREATE NEW CHAT
# --------------------------------------------------

@ai_tutor_bp.route("/api/chats", methods=["POST"])
@login_required
def create_chat():

    chat = TutorChat(
        user_id=current_user.id,
        title="New conversation"
    )

    db.session.add(chat)
    db.session.commit()

    return jsonify({
        "success": True,
        "chat": {
            "id": chat.id,
            "title": chat.title
        }
    })


# --------------------------------------------------
# LOAD CHAT MESSAGES
# --------------------------------------------------

@ai_tutor_bp.route(
    "/api/chats/<int:chat_id>/messages",
    methods=["GET"]
)
@login_required
def get_messages(chat_id):

    chat = get_user_chat(chat_id)

    if not chat:
        return jsonify({
            "success": False,
            "error": "Conversation not found."
        }), 404

    return jsonify({
        "success": True,
        "messages": [
            {
                "role": message.role,
                "content": message.content
            }
            for message in chat.messages
        ]
    })


# --------------------------------------------------
# SEND MESSAGE
# --------------------------------------------------

@ai_tutor_bp.route("/api/send", methods=["POST"])
@login_required
def send_message():

    data = request.get_json(silent=True) or {}

    question = data.get("message", "").strip()
    chat_id = data.get("chat_id")
    course = data.get("course", "").strip()

    if not question:
        return jsonify({
            "success": False,
            "error": "Please enter a question."
        }), 400

    if len(question) > 5000:
        return jsonify({
            "success": False,
            "error": "Message is too long. Maximum 5000 characters."
        }), 400

    if not chat_id:
        return jsonify({
            "success": False,
            "error": "Please start a conversation."
        }), 400

    chat = get_user_chat(chat_id)

    if not chat:
        return jsonify({
            "success": False,
            "error": "Conversation not found."
        }), 404

    history = TutorMessage.query.filter_by(
        chat_id=chat.id
    ).order_by(
        TutorMessage.created_at.asc()
    ).all()

    user_message = TutorMessage(
        chat_id=chat.id,
        role="user",
        content=question
    )

    db.session.add(user_message)

    if chat.title == "New conversation":
        chat.title = question[:55] + ("..." if len(question) > 55 else "")

    chat.updated_at = datetime.utcnow()
    db.session.commit()

    try:
        answer = generate_tutor_response(
            question=question,
            history=history,
            course=course or None
        )

        assistant_message = TutorMessage(
            chat_id=chat.id,
            role="assistant",
            content=answer
        )

        db.session.add(assistant_message)
        chat.updated_at = datetime.utcnow()
        db.session.commit()

        return jsonify({
            "success": True,
            "answer": answer,
            "chat_id": chat.id,
            "title": chat.title
        })

    except Exception as error:
        db.session.rollback()
        print("LearnQuest AI Tutor Error:", error)

        return jsonify({
            "success": False,
            "error": (
                "Sorry, I couldn't generate an answer right now. "
                "Please check your internet connection and try again."
            )
        }), 502


# --------------------------------------------------
# DELETE CHAT
# --------------------------------------------------

@ai_tutor_bp.route(
    "/api/chats/<int:chat_id>",
    methods=["DELETE"]
)
@login_required
def delete_chat(chat_id):

    chat = get_user_chat(chat_id)

    if not chat:
        return jsonify({
            "success": False,
            "error": "Conversation not found."
        }), 404

    db.session.delete(chat)
    db.session.commit()

    return jsonify({"success": True})

from flask import Blueprint, request, jsonify
from models.message_model import save_message, get_messages
from services.gemini_service import get_gemini_response
from utils.formatter import format_conversation

chat_bp = Blueprint("chat", __name__)

@chat_bp.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_id = data.get("user_id")
    message = data.get("message")

    # Save user message
    save_message(user_id, "user", message)

    # Get history
    messages = get_messages(user_id)
    prompt = format_conversation(messages)

    # Gemini response
    reply = get_gemini_response(prompt)

    # Save bot reply
    save_message(user_id, "assistant", reply)

    return jsonify({"reply": reply})
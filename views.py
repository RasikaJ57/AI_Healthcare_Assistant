import json
import logging
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST
from .ai_service import get_ai_response
from .models import ChatMessage

logger = logging.getLogger(__name__)

def home(request):
    if not request.session.session_key:
        request.session.create()
    history = ChatMessage.objects.filter(session_key=request.session.session_key)
    return render(request, "chatbot/index.html", {"messages": history})

@require_POST
def send_message(request):
    try:
        data = json.loads(request.body.decode("utf-8"))
        message = str(data.get("message", "")).strip()
        if not message:
            return JsonResponse({"error": "Please type a question first."}, status=400)
        if len(message) > 2000:
            return JsonResponse({"error": "Please keep your question under 2,000 characters."}, status=400)
        if not request.session.session_key:
            request.session.create()
        reply = get_ai_response(message)
        ChatMessage.objects.create(
            session_key=request.session.session_key,
            user_message=message,
            bot_response=reply,
        )
        return JsonResponse({"reply": reply})
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid request format."}, status=400)
    except Exception:
        logger.exception("Healthcare assistant request failed")
        return JsonResponse(
            {"error": "Could not get an AI reply. Check your .env API key, model name, internet connection, and Groq account limits."},
            status=502,
        )

import json
from django.http import JsonResponse, HttpResponseNotAllowed
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import authenticate, login, logout

# NOTE:
# This is a TEMPLATE file with TODOs.
# Fill in these endpoints according to your capstone instructions.

@csrf_exempt
def login_view(request):
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])
    try:
        payload = json.loads(request.body.decode("utf-8") or "{}")
    except json.JSONDecodeError:
        payload = {}
    username = payload.get("username")
    password = payload.get("password")

    # TODO: Ensure your frontend/login form matches these keys or adjust accordingly.
    user = authenticate(request, username=username, password=password)
    if not user:
        return JsonResponse({"status": "error", "message": "Invalid credentials"}, status=401)
    login(request, user)
    return JsonResponse({"status": "ok", "username": user.username})

@csrf_exempt
def logout_view(request):
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])
    logout(request)
    return JsonResponse({"status": "ok"})

def dealers_view(request):
    # TODO: Replace with your dealer data source (DB/service).
    # This placeholder returns an empty list.
    return JsonResponse({"dealers": []})

def dealer_by_id_view(request, dealer_id: int):
    # TODO: Replace with real lookup.
    return JsonResponse({"dealer": None, "dealer_id": dealer_id})

def dealers_by_state_view(request, state: str):
    # TODO: Replace with real filtering.
    return JsonResponse({"dealers": [], "state": state})

def dealer_reviews_view(request, dealer_id: int):
    # TODO: Replace with real review lookup.
    return JsonResponse({"reviews": [], "dealer_id": dealer_id})

def all_carmakes_view(request):
    # TODO: Replace with real car makes/models source.
    return JsonResponse({"carmakes": []})

@csrf_exempt
def sentiment_view(request):
    # TODO: Replace with real sentiment analysis integration.
    # For now: echoes input text.
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])
    try:
        payload = json.loads(request.body.decode("utf-8") or "{}")
    except json.JSONDecodeError:
        payload = {}
    text = payload.get("text", "")
    return JsonResponse({"text": text, "sentiment": "TODO"})

import json
from django.http import JsonResponse, HttpResponseNotAllowed
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import authenticate, login, logout


DEALERS = [
    {
        "id": 1,
        "full_name": "Superior Auto Mall",
        "short_name": "Superior Auto",
        "city": "Wichita",
        "state": "Kansas",
        "st": "KS",
        "address": "123 Market Street, Wichita, KS",
        "zip": "67202",
        "lat": 37.6872,
        "long": -97.3301,
    },
    {
        "id": 2,
        "full_name": "Topeka Premier Cars",
        "short_name": "Premier Cars",
        "city": "Topeka",
        "state": "Kansas",
        "st": "KS",
        "address": "45 Capital Avenue, Topeka, KS",
        "zip": "66603",
        "lat": 39.0473,
        "long": -95.6752,
    },
    {
        "id": 3,
        "full_name": "Austin Family Motors",
        "short_name": "Family Motors",
        "city": "Austin",
        "state": "Texas",
        "st": "TX",
        "address": "900 Congress Avenue, Austin, TX",
        "zip": "78701",
        "lat": 30.2672,
        "long": -97.7431,
    },
]

REVIEWS = [
    {
        "id": 101,
        "dealership": 1,
        "name": "Alex Johnson",
        "purchase": True,
        "review": "Fantastic services",
        "purchase_date": "2024-04-15",
        "car_make": "Toyota",
        "car_model": "Camry",
        "car_year": 2022,
        "sentiment": "positive",
    },
    {
        "id": 102,
        "dealership": 1,
        "name": "Maria Smith",
        "purchase": False,
        "review": "Helpful staff and quick response.",
        "purchase_date": "2024-05-10",
        "car_make": "Honda",
        "car_model": "Civic",
        "car_year": 2021,
        "sentiment": "positive",
    },
    {
        "id": 103,
        "dealership": 2,
        "name": "Chris Lee",
        "purchase": True,
        "review": "Clean showroom and transparent pricing.",
        "purchase_date": "2024-03-20",
        "car_make": "Ford",
        "car_model": "Focus",
        "car_year": 2020,
        "sentiment": "positive",
    },
]

CARMAKES = [
    {
        "id": 1,
        "name": "Toyota",
        "models": [
            {"id": 1, "name": "Camry"},
            {"id": 2, "name": "Corolla"},
            {"id": 3, "name": "RAV4"},
        ],
    },
    {
        "id": 2,
        "name": "Honda",
        "models": [
            {"id": 4, "name": "Civic"},
            {"id": 5, "name": "Accord"},
            {"id": 6, "name": "CR-V"},
        ],
    },
    {
        "id": 3,
        "name": "Ford",
        "models": [
            {"id": 7, "name": "Focus"},
            {"id": 8, "name": "Mustang"},
            {"id": 9, "name": "Explorer"},
        ],
    },
]


def _payload(request):
    try:
        return json.loads(request.body.decode("utf-8") or "{}")
    except Exception:
        return {}


@csrf_exempt
def login_view(request):
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])

    payload = _payload(request)
    username = payload.get("username") or payload.get("userName")
    password = payload.get("password")

    user = authenticate(request, username=username, password=password)

    if user:
        login(request, user)
        return JsonResponse({
            "status": "success",
            "message": "User logged in successfully",
            "username": user.username,
        })

    return JsonResponse({
        "status": "error",
        "message": "Invalid credentials",
    }, status=401)


@csrf_exempt
def logout_view(request):
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])

    logout(request)
    return JsonResponse({
        "status": "success",
        "message": "User logged out successfully",
    })


def dealers_view(request):
    return JsonResponse({"dealers": DEALERS})


def dealer_by_id_view(request, dealer_id: int):
    dealer = next((d for d in DEALERS if d["id"] == dealer_id), None)
    if not dealer:
        return JsonResponse({"error": "Dealer not found", "dealer_id": dealer_id}, status=404)
    return JsonResponse({"dealer": dealer})


def dealers_by_state_view(request, state: str):
    normalized = state.strip().lower()
    dealers = [
        d for d in DEALERS
        if d["state"].lower() == normalized or d["st"].lower() == normalized
    ]
    return JsonResponse({"state": state, "dealers": dealers})


def dealer_reviews_view(request, dealer_id: int):
    reviews = [r for r in REVIEWS if r["dealership"] == dealer_id]
    return JsonResponse({"dealer_id": dealer_id, "reviews": reviews})


def all_carmakes_view(request):
    return JsonResponse({"car_makes": CARMAKES})


@csrf_exempt
def sentiment_view(request):
    if request.method not in ["GET", "POST"]:
        return HttpResponseNotAllowed(["GET", "POST"])

    if request.method == "POST":
        payload = _payload(request)
        text = payload.get("text") or payload.get("review") or ""
    else:
        text = request.GET.get("text", "")

    lower = text.lower()
    if any(word in lower for word in ["fantastic", "great", "excellent", "good", "helpful"]):
        sentiment = "positive"
    elif any(word in lower for word in ["bad", "poor", "terrible", "awful"]):
        sentiment = "negative"
    else:
        sentiment = "neutral"

    return JsonResponse({
        "text": text,
        "sentiment": sentiment,
    })

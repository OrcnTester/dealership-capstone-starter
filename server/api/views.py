import json
from urllib.parse import unquote

from django.contrib.auth import authenticate, login, logout
from django.http import JsonResponse, HttpResponseNotAllowed
from django.views.decorators.csrf import csrf_exempt


STATE_DATA = [
    ("Kansas", "KS", "Wichita"),
    ("Kansas", "KS", "Topeka"),
    ("Kansas", "KS", "Kansas City"),
    ("Texas", "TX", "Austin"),
    ("California", "CA", "Los Angeles"),
    ("Florida", "FL", "Miami"),
    ("New York", "NY", "New York"),
    ("Illinois", "IL", "Chicago"),
    ("Ohio", "OH", "Columbus"),
    ("Arizona", "AZ", "Phoenix"),
]


def build_dealers():
    dealers = []
    for i in range(1, 51):
        state, st, city = STATE_DATA[(i - 1) % len(STATE_DATA)]
        dealers.append({
            "_id": f"dealer-{i:03d}",
            "id": i,
            "city": city,
            "state": state,
            "st": st,
            "address": f"{100 + i} Auto Plaza Drive, {city}, {st}",
            "zip": f"{66000 + i}",
            "lat": round(37.0 + (i * 0.01), 4),
            "long": round(-97.0 - (i * 0.01), 4),
            "full_name": f"Best Cars Dealer {i}",
            "short_name": f"Dealer {i}",
        })
    return dealers


DEALERS = build_dealers()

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
]

CAR_MODELS = [
    {"CarMake": "Toyota", "CarModel": "Camry"},
    {"CarMake": "Toyota", "CarModel": "Corolla"},
    {"CarMake": "Toyota", "CarModel": "RAV4"},
    {"CarMake": "Honda", "CarModel": "Civic"},
    {"CarMake": "Honda", "CarModel": "Accord"},
    {"CarMake": "Honda", "CarModel": "CR-V"},
    {"CarMake": "Ford", "CarModel": "Focus"},
    {"CarMake": "Ford", "CarModel": "Mustang"},
    {"CarMake": "Ford", "CarModel": "Explorer"},
    {"CarMake": "Chevrolet", "CarModel": "Malibu"},
    {"CarMake": "Chevrolet", "CarModel": "Tahoe"},
    {"CarMake": "Nissan", "CarModel": "Altima"},
    {"CarMake": "Nissan", "CarModel": "Sentra"},
    {"CarMake": "BMW", "CarModel": "X5"},
    {"CarMake": "Mercedes-Benz", "CarModel": "C-Class"},
]


def _payload(request):
    try:
        return json.loads(request.body.decode("utf-8") or "{}")
    except Exception:
        return {}


def _sentiment(text):
    lower = text.lower()
    if any(word in lower for word in ["fantastic", "great", "excellent", "good", "helpful"]):
        return "positive"
    if any(word in lower for word in ["bad", "poor", "terrible", "awful"]):
        return "negative"
    return "neutral"


@csrf_exempt
def login_view(request):
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])

    payload = _payload(request)
    username = payload.get("userName") or payload.get("username")
    password = payload.get("password")

    user = authenticate(request, username=username, password=password)
    if user:
        login(request, user)
        return JsonResponse({
            "userName": user.username,
            "status": "Authenticated",
        })

    return JsonResponse({
        "userName": username or "",
        "status": "Failed",
    }, status=401)


@csrf_exempt
def logout_view(request):
    if request.method not in ["GET", "POST"]:
        return HttpResponseNotAllowed(["GET", "POST"])

    logout(request)
    return JsonResponse({
        "userName": "",
        "status": "Logged out",
    })


def dealers_view(request):
    return JsonResponse(DEALERS, safe=False)


def dealer_by_id_view(request, dealer_id: int):
    dealer = next((d for d in DEALERS if d["id"] == dealer_id), None)
    if not dealer:
        return JsonResponse([], safe=False)
    return JsonResponse([dealer], safe=False)


def dealers_by_state_view(request, state: str):
    normalized = state.strip().lower()
    dealers = [
        d for d in DEALERS
        if d["state"].lower() == normalized or d["st"].lower() == normalized
    ]
    return JsonResponse(dealers, safe=False)


def dealer_reviews_view(request, dealer_id: int):
    reviews = [r for r in REVIEWS if r["dealership"] == dealer_id]
    return JsonResponse({"dealer_id": dealer_id, "reviews": reviews})


def all_carmakes_view(request):
    return JsonResponse({"CarModels": CAR_MODELS})


@csrf_exempt
def sentiment_view(request):
    if request.method == "POST":
        payload = _payload(request)
        text = payload.get("text") or payload.get("review") or ""
    else:
        text = request.GET.get("text", "")

    return JsonResponse({"sentiment": _sentiment(text)})


def analyze_text_view(request, text: str):
    decoded_text = unquote(text)
    return JsonResponse({"sentiment": _sentiment(decoded_text)})

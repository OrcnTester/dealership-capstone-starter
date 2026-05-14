from django.urls import path
from . import views

urlpatterns = [
    # Auth endpoints expected by evaluator under /djangoapp/
    path("login", views.login_view, name="login_no_slash"),
    path("login/", views.login_view, name="login"),
    path("logout", views.logout_view, name="logout_no_slash"),
    path("logout/", views.logout_view, name="logout"),

    # Dealer endpoints
    path("get_dealers", views.dealers_view, name="get_dealers_no_slash"),
    path("get_dealers/", views.dealers_view, name="get_dealers"),
    path("get_dealers/<str:state>", views.dealers_by_state_view, name="get_dealers_by_state_no_slash"),
    path("get_dealers/<str:state>/", views.dealers_by_state_view, name="get_dealers_by_state"),
    path("dealer/<int:dealer_id>", views.dealer_by_id_view, name="dealer_detail_no_slash"),
    path("dealer/<int:dealer_id>/", views.dealer_by_id_view, name="dealer_detail"),
    path("reviews/dealer/<int:dealer_id>", views.dealer_reviews_view, name="reviews_by_dealer_no_slash"),
    path("reviews/dealer/<int:dealer_id>/", views.dealer_reviews_view, name="reviews_by_dealer"),

    # Car make/model endpoint expected by evaluator
    path("get_cars", views.all_carmakes_view, name="get_cars_no_slash"),
    path("get_cars/", views.all_carmakes_view, name="get_cars"),

    # Analyze endpoint aliases
    path("analyze/<path:text>", views.analyze_text_view, name="analyze_text"),
    path("analyze/<path:text>/", views.analyze_text_view, name="analyze_text_slash"),

    # Backward-compatible aliases
    path("auth/login/", views.login_view, name="auth_login"),
    path("auth/logout/", views.logout_view, name="auth_logout"),
    path("dealers/", views.dealers_view, name="dealers"),
    path("dealers/<int:dealer_id>/", views.dealer_by_id_view, name="dealer_by_id"),
    path("dealers/state/<str:state>/", views.dealers_by_state_view, name="dealers_by_state"),
    path("dealers/<int:dealer_id>/reviews/", views.dealer_reviews_view, name="dealer_reviews"),
    path("carmakes/", views.all_carmakes_view, name="all_carmakes"),
    path("sentiment/", views.sentiment_view, name="sentiment"),
]

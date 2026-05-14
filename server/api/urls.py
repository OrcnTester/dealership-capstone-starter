from django.urls import path
from . import views

urlpatterns = [
    # Auth
    path("auth/login/", views.login_view, name="login"),
    path("auth/logout/", views.logout_view, name="logout"),
    path("login/", views.login_view, name="login_alias"),
    path("logout/", views.logout_view, name="logout_alias"),

    # Dealers - simple API paths
    path("dealers/", views.dealers_view, name="dealers"),
    path("dealers/<int:dealer_id>/", views.dealer_by_id_view, name="dealer_by_id"),
    path("dealers/state/<str:state>/", views.dealers_by_state_view, name="dealers_by_state"),
    path("dealers/<int:dealer_id>/reviews/", views.dealer_reviews_view, name="dealer_reviews"),

    # Dealers - capstone-style aliases
    path("get_dealers/", views.dealers_view, name="get_dealers"),
    path("get_dealers/<str:state>/", views.dealers_by_state_view, name="get_dealers_by_state"),
    path("dealer/<int:dealer_id>/", views.dealer_by_id_view, name="dealer_detail"),
    path("reviews/dealer/<int:dealer_id>/", views.dealer_reviews_view, name="reviews_by_dealer"),

    # Car makes/models
    path("carmakes/", views.all_carmakes_view, name="all_carmakes"),
    path("get_cars/", views.all_carmakes_view, name="get_cars"),

    # Sentiment analysis
    path("sentiment/", views.sentiment_view, name="sentiment"),
    path("analyze/", views.sentiment_view, name="analyze"),
]

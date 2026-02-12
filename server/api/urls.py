from django.urls import path
from . import views

urlpatterns = [
    # Auth (placeholders - implement for your project)
    path("auth/login/", views.login_view, name="login"),
    path("auth/logout/", views.logout_view, name="logout"),

    # Dealers (placeholders - implement for your project)
    path("dealers/", views.dealers_view, name="dealers"),
    path("dealers/<int:dealer_id>/", views.dealer_by_id_view, name="dealer_by_id"),
    path("dealers/state/<str:state>/", views.dealers_by_state_view, name="dealers_by_state"),
    path("dealers/<int:dealer_id>/reviews/", views.dealer_reviews_view, name="dealer_reviews"),

    # Car makes/models (placeholder)
    path("carmakes/", views.all_carmakes_view, name="all_carmakes"),

    # Sentiment analysis (placeholder)
    path("sentiment/", views.sentiment_view, name="sentiment"),
]

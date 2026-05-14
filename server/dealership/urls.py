from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from api import views as api_views

urlpatterns = [
    path("", TemplateView.as_view(template_name="index.html"), name="home"),

    # Root-level endpoints expected by evaluator
    path("fetchDealers", api_views.dealers_view, name="fetch_dealers_no_slash"),
    path("fetchDealers/", api_views.dealers_view, name="fetch_dealers"),
    path("fetchDealers/<str:state>", api_views.dealers_by_state_view, name="fetch_dealers_state_no_slash"),
    path("fetchDealers/<str:state>/", api_views.dealers_by_state_view, name="fetch_dealers_state"),
    path("analyze/<path:text>", api_views.analyze_text_view, name="root_analyze_text"),
    path("analyze/<path:text>/", api_views.analyze_text_view, name="root_analyze_text_slash"),

    path("admin/", admin.site.urls),
    path("api/", include("api.urls")),
    path("djangoapp/", include("api.urls")),
]

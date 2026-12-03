from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView
from articles.views import ArticleListView

urlpatterns = [
    path("", RedirectView.as_view(pattern_name="articles:list", permanent=False)),
    path("artic/es", RedirectView.as_view(pattern_name="articles:list", permanent=False)),
    path("articles", ArticleListView.as_view()),
    path("articles/", include("articles.urls")),
    path("admin/", admin.site.urls),
]

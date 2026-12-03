from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, UpdateView
from .forms import ArticleForm
from .models import Article

class ArticleListView(ListView):
    model = Article
    template_name = "articles/list.html"
    context_object_name = "articles"

class ArticleCreateView(CreateView):
    model = Article
    form_class = ArticleForm
    template_name = "articles/form.html"
    success_url = reverse_lazy("articles:list")
    extra_context = {"page_title": "Новая статья", "eyebrow": "Создание", "submit_label": "Опубликовать"}

class ArticleUpdateView(UpdateView):
    model = Article
    form_class = ArticleForm
    template_name = "articles/form.html"
    success_url = reverse_lazy("articles:list")
    extra_context = {"page_title": "Редактировать статью", "eyebrow": "Редактирование", "submit_label": "Сохранить изменения"}

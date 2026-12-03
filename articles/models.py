from django.db import models

class Article(models.Model):
    title = models.CharField("Заголовок", max_length=200)
    content = models.TextField("Текст статьи")
    created_at = models.DateTimeField("Создана", auto_now_add=True)
    updated_at = models.DateTimeField("Обновлена", auto_now=True)

    class Meta:
        ordering = ["-created_at", "-id"]
        verbose_name = "статья"
        verbose_name_plural = "статьи"

    def __str__(self):
        return self.title

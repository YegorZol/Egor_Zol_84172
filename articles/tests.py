from django.test import TestCase
from django.urls import reverse
from .models import Article

class ArticleViewsTests(TestCase):
    def test_create_list_and_edit_article(self):
        self.assertEqual(self.client.get("/articles").status_code, 200)
        response = self.client.get(reverse("articles:list"))
        self.assertContains(response, "Пока нет статей")

        response = self.client.post(reverse("articles:create"), {
            "title": "Первая <статья>", "content": "Учебный текст"
        })
        self.assertRedirects(response, reverse("articles:list"))

        article = Article.objects.get()
        response = self.client.get(reverse("articles:list"))
        self.assertContains(response, "Первая &lt;статья&gt;")
        self.assertNotContains(response, "Первая <статья>")
        self.assertContains(response, "Учебный текст")

        response = self.client.post(reverse("articles:edit", args=[article.pk]), {
            "title": "Обновлено", "content": "Новый текст"
        })
        self.assertRedirects(response, reverse("articles:list"))
        article.refresh_from_db()
        self.assertEqual((article.title, article.content), ("Обновлено", "Новый текст"))

    def test_validation_and_missing_article(self):
        response = self.client.post(reverse("articles:create"), {
            "title": "", "content": "Текст"
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Обязательное поле")
        self.assertFalse(Article.objects.exists())
        self.assertEqual(self.client.get(reverse("articles:edit", args=[99])).status_code, 404)

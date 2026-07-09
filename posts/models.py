from django.contrib.auth.models import User
from django.db import models

class Post(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    rate = models.IntegerField()
    created_at = models.DateTimeField(auto_now=True)
    image = models.ImageField(null=True, blank=True)
    user = models.ForeignKey(
        User, models.CASCADE, null=True, blank=True, related_name="posts"
    )

    is_published = models.BooleanField(default=True, verbose_name="Опубликовано")

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Пост"
        verbose_name_plural = "Посты"

    def str(self) -> str:
        return f"{self.title}    {self.pk}"


    def get_stars(self) -> str:
        if self.rate:
            return '★' * self.rate + '☆' * (10 - self.rate)
        return "Нет рейтинга"

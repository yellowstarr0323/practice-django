from django.db import models


class Board(models.Model):
    author = models.ForeignKey(
        "users.User",
        on_delete=models.CASCADE,
        related_name="boards",
    )

    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

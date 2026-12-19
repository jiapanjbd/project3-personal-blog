"""One BlogPost record holds a single article."""
from django.contrib.auth.models import User
from django.db import models


class BlogPost(models.Model):
    title = models.CharField(max_length=200)          # Article heading
    text = models.TextField()                         # Full article
    date_added = models.DateTimeField(auto_now_add=True)  # When it was created
    owner = models.ForeignKey(User, on_delete=models.CASCADE)  # The user who wrote it

    class Meta:
        ordering = ['-date_added']

    def __str__(self):
        return self.title

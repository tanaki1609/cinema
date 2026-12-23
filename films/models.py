from django.db import models


class Film(models.Model):
    class Meta:
        ordering = ['title']
    title = models.CharField(max_length=255)
    text = models.TextField(null=True, blank=True)
    rating = models.FloatField()
    release_year = models.IntegerField()
    is_hit = models.BooleanField(default=True)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.title} / {self.release_year}'

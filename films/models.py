from django.db import models


class Director(models.Model):
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    birthday = models.DateField()

    def __str__(self):
        return f'{self.first_name} {self.last_name}'


class Genre(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Film(models.Model):
    class Meta:
        ordering = ['title']

    genres = models.ManyToManyField(Genre)
    director = models.ForeignKey(Director, on_delete=models.CASCADE, null=True)
    title = models.CharField(max_length=255)
    text = models.TextField(null=True, blank=True)
    rating = models.FloatField()
    release_year = models.IntegerField()
    is_hit = models.BooleanField(default=True)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.title} / {self.release_year}'

    @property
    def director_fio(self):
        return self.director.__str__()


class Review(models.Model):
    text = models.TextField()
    stars = models.IntegerField(choices=((i, i) for i in range(1, 11)), default=7)
    film = models.ForeignKey(Film, on_delete=models.CASCADE,
                             related_name='reviews')

    def __str__(self):
        return self.text

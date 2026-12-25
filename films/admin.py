from django.contrib import admin
from .models import Film, Director, Genre, Review


class ReviewInline(admin.StackedInline):
    model = Review
    extra = 1


class FilmAdmin(admin.ModelAdmin):
    inlines = [ReviewInline]


admin.site.register(Film, FilmAdmin)
admin.site.register(Director)
admin.site.register(Genre)
admin.site.register(Review)

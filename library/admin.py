from django.contrib import admin
from library.models import Book, Category, Genre
# Register your models here.
admin.site.register(Book)
admin.site.register(Category)
admin.site.register(Genre)

from django.db import models

# Create your models here.

class Category(models.Model):
    age = models.CharField(default='0+', null=True)
    def __str__(self):
        return f'{self.age}'
class Genre(models.Model):
    genre = models.CharField(default='-')
    def __str__(self):
        return f'{self.genre}'
class Book(models.Model):
    image = models.ImageField(null=True, blank=True, upload_to='books/')
    name = models.CharField(max_length=255)
    page = models.IntegerField(default=0)
    description = models.TextField(null=True, blank=True, default='-')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)
    genre = models.ManyToManyField(Genre, null=True, blank=True)
    def __str__(self):
        return f'{self.name} - {self.page}'


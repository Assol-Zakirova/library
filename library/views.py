from django.shortcuts import render, redirect
from library.models import Book, Category, Genre
from library.forms import CreateBookForm
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
# Create your views here.
def base(request):
    if request.method == 'GET':
        return render(request, 'base.html')
@login_required(login_url="/login/")
def age(request):
    if request.method == 'GET':
        categories = Category.objects.all()
        return render(request, 'books/age.html', context={'categories': categories})
@login_required(login_url="/login/")
def genre(request):
    if request.method == 'GET':
        genres = Genre.objects.all()
        return render(request, 'books/genre.html', context={'genres': genres})
@login_required(login_url="/login/")
def book_list(request):
    if request.method == 'GET':
        books = Book.objects.all()
        if request.GET.get('age'):
            books = Book.objects.filter(category__age=request.GET.get('age'))
        if request.GET.get('genre_id'):
            books = Book.objects.filter(genre__id=request.GET.get('genre_id'))
        return render(request, 'books/list_book.html', context={'books': books})
        

def book_detail(request, book_id):
    if request.method == 'GET':
        book = Book.objects.get(id=book_id)
        return render(request, 'books/book_detail.html', context={'book':book})
@login_required(login_url="/login/")
def create_book(request):
    if request.method == 'GET':
        forms = CreateBookForm()
        return render(request, 'books/book_create.html', context={'forms': forms})
    elif request.method == 'POST':
        forms = CreateBookForm(request.POST, request.FILES)
        if forms.is_valid():
            Book.objects.create(
                name = forms.cleaned_data.get('name'),
                page = forms.cleaned_data.get('page'),
                image = forms.cleaned_data.get('image')
            )
            return redirect('/book/')
        return HttpResponse('Error')
@login_required(login_url="/login/")
def delete_book(request, book_id):
    if request.method == 'GET':
        Book.objects.filter(id=book_id).delete()
        return redirect('/book/')


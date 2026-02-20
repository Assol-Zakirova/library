"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from library.views import book_list, book_detail, base, age, genre, create_book, delete_book
from django.conf.urls import static
from django.conf import settings
from users.views import register, login_user, logout_user, profile, update_profile
users = [
    path('register/', register),
    path('login/', login_user),
    path('logout/', logout_user),
    path('profile/', profile),
    path('update/', update_profile)
]
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', base),
    path('book/', book_list),
    path('book/<int:book_id>/', book_detail),
    path('age/', age),
    path('genre/', genre),
    path('create_book/', create_book),
    path('delete_book/<int:book_id>/', delete_book),
    *users
]+static.static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)\


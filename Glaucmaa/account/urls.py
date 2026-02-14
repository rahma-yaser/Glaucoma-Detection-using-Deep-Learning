from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
urlpatterns = [
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('forget_password/', views.forgetpass, name='forget_password')
]
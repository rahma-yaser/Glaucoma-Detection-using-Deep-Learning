"""glaucoma URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.1/topics/http/urls/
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
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
import home.views
import prediction.views
import history.views
from account import views
from django.contrib.auth import views as auth_views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('home', include('home.url'), name='home'),
    path('', include('home.url'), name='login'),
    path('login', views.login_page, name='login'),
    path('logout', views.logout_user, name='logout'),
    path('registration', views.register, name='register'),
    path('prediction', prediction.views.prediction, name='prediction'),
    path('history/', prediction.views.hist, name='history'),
    path('delete/<int:id>', prediction.views.delete_rec, name='delete'),
    path('password_reset', views.forgetpass, name='password_reset'),
    path('reset_done', views.reset_done, name='reset_done'),
    path('password_change/<token>', views.changepass, name='password_change'),
    path('password_reset_complete', views.change_done, name='password_reset_complete'),
    path('view/<int:id>',prediction.views.view_rec,name='view'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)



'''
    path('password_reset', auth_views.PasswordResetView.as_view(template_name='forget_password.html'), name='password_reset'),
    path('password_reset_done', auth_views.PasswordResetDoneView.as_view(template_name='reset_done.html'), name='password_reset_done'),
    path('password_reset_confirm/<uidb64>/<token>', auth_views.PasswordResetConfirmView.as_view(template_name='change_password.html'), name='password_reset_confirm'),
    path('password_reset_complete', auth_views.PasswordResetCompleteView.as_view(template_name='password_reset_complete.html'), name='password_reset_complete'),
    '''
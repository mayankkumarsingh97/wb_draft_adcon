from django.urls import path
from django.conf.urls import url
from django.urls import path, re_path

from . import views

app_name = 'home'

urlpatterns = [
    path('profile',views.profile, name="profile"),
    path('update-profile/<int:id>',views.updateprofile, name="updateprofile"),
    ]

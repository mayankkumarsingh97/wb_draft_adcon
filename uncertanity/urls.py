from django.urls import path, re_path

from . import views

app_name = 'uuc'

urlpatterns = [
    path('adduncertanity', views.adduncertanity, name="adduncertanity"),

    ]
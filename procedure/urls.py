from django.urls import path
from django.conf.urls import url
from django.urls import path, re_path

from . import views

app_name = 'opportunity'

urlpatterns = [
path('addprocedure', views.addprocedure, name="addprocedure"),

]

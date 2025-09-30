
from django.urls import path
from django.conf.urls import url
from django.urls import path, re_path

from . import views

app_name = 'uuc'

urlpatterns = [
    path('createnewuuc', views.add_new_uuc, name="createnewuuc"),
    path('addUUC', views.addUUC, name="addUUC"),
    path('updateuuc/<int:id>', views.update_uuc, name="updateuuc"),
    path('viewuuc/<int:id>', views.view_uuc, name="viewuuc"),
    path('deleteuuc/<int:id>', views.delete_uuc, name="deleteuuc"),
    path('addnewin/<int:id>', views.delete_uuc, name="deleteuuc"),
    
    ]

from django.urls import path
from django.conf.urls import url
from django.urls import path, re_path

from . import views

app_name = 'opportunity'

urlpatterns = [
    path('add-opportunity',views.addopportunity,name="addopportunity"),
    path('update-opportunity/<int:id>',views.updateopportunity,name="updateopportunity"),
    path('view-opportunity/<int:id>',views.viewopportunity,name="viewopportunity"),
    path('delete-opportunity/<int:id>',views.deleteopportunity,name="deleteopportunity"),
    path('convert-opportunity/<int:id>',views.convertedopportunity,name="convertedopportunity"),
    ]

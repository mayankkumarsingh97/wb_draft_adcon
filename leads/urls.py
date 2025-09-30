from django.urls import path
from django.conf.urls import url
from django.urls import path, re_path

from . import views

app_name = 'leads'

urlpatterns = [
    path('lead',views.leads,name="lead"),
    path('add-lead',views.addlead,name="addlead"),
    path('update-lead/<int:id>',views.updateLead,name="updatelead"),
    path('view-lead/<int:id>',views.viewLead,name="viewlead"),
    path('delete-lead/<int:id>',views.deleteLead,name="deleteLead"),
    path('convert-lead/<int:id>',views.convertLead,name="convertLead"),
    ]

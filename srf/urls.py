from django.urls import path
from django.conf.urls import url
from django.urls import path, re_path

from . import views

app_name = 'srf'

urlpatterns = [
    #SRF
    path('SRF-Dashboard',views.srfdashboard,name="srfdashboard"),
    path('add-srf',views.newSRF,name="newSRF"),
    path('update-srf/<int:id>',views.updateSRF,name="updateSRF"),
    path('view-srf/<int:id>',views.viewSRF,name="viewSRF"),
    path('delete-srf/<int:id>',views.deleteSRF,name="deleteSRF"),
    path('sendsrf/<int:id>',views.sendsrf,name="sendsrf"),
    path('sendsrf1/<int:id>',views.sendsrf1,name="sendsrf1"),

    ]

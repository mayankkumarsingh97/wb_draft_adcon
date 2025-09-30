from django.urls import path
from django.conf.urls import url
from django.urls import path, re_path

from . import views

app_name = 'accounts'

urlpatterns = [
    path('Account-Dashboard', views.accountdashboard, name="accountdashboard"),
    path('add-account',views.addaccount,name="addaccount"),
    path('update-account/<int:id>',views.updateaccount,name="updateaccount"),
    path('view-account/<int:id>',views.viewaccount,name="viewaccount"),
    path('delete-account/<int:id>',views.deleteaccount,name="deleteaccount"),
    ]

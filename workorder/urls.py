from django.urls import path
from django.conf.urls import url
from django.urls import path, re_path

from . import views

app_name = 'workorder'

urlpatterns = [
    path('work-order-dashboard',views.workingorderdashboard,name="workingorderdashboard"),
    path('add-work-order',views.addworkorder,name="addworkorder"),
    path('update-work-order/<int:id>',views.updateworkorder,name="updateworkorder"),
    path('view-work-order/<int:id>',views.viewworkorder,name="viewworkorder"),
    path('delete-work-order/<int:id>',views.deleteworkorder,name="deleteworkorder"),
    path('convert-to-srf/<int:id>', views.pushtosrf, name="pushtosrf"),


    ]

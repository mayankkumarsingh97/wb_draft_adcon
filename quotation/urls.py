from django.urls import path
from django.conf.urls import url
from django.urls import path, re_path

from . import views

app_name = 'quotation'

urlpatterns = [
    path('Quotation-Dashboard',views.quotationdashboard,name="quotationdashboard"),
    path('add-quotation',views.newQuotation,name="newQuotation"),
    path('update-quotation/<int:id>',views.updateQuotation,name="updateQuotation"),
    path('view-quotation/<int:id>',views.viewQuotation,name="viewQuotation"),
    path('delete-quotation/<int:id>',views.deleteQuotation,name="deleteQuotation"),
    # path('create-new-workorder/<int:id>',views.pushtoworkorder,name="pushtoworkorder"),
    path('sendquotation/<int:id>',views.sendquotation,name="sendquotation"),
    path('sendquotation1/<int:id>',views.sendquotation1,name="sendquotation1"),
    path('getContact',views.getContact,name="getContact"),


    path('pushquotation-to-workorder/<int:id>',views.pushquotationtoworkorder,name="pushquotationtoworkorder"),
    ]

from django.urls import path
from django.conf.urls import url
from django.urls import path, re_path

from . import views

app_name = 'enquiry'

urlpatterns = [
    path('Enquiry-Dashboard',views.enquirydashboard,name="enquirydashboard"),
    path('add-new-enquiry',views.enqnewcreate,name="enqnewcreate"),
    path('enqleadcreate',views.enqleadcreate,name="enqleadcreate"),
    path('enqoppcreate',views.enqoppcreate,name="enqoppcreate"),
    path('enqacccreate',views.enqacccreate,name="enqacccreate"),
    path('enqleadview/<int:id>',views.enqleadview,name="enqleadview"),
    path('enqoppview',views.enqoppview,name="enqoppview"),
    path('enqaccview',views.enqaccview,name="enqaccview"),
    path('enqnewview/<int:id>',views.enqnewview,name="enqnewview"),
    path('enqnewupdate/<int:id>',views.enqnewupdate,name="enqnewupdate"),
    path('enqnewdelete/<int:id>',views.deletenewEnquiry,name="enqnewdelete"),

    ]


from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views
from django.urls import include, path
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from django.conf.urls import url
from rest_framework import permissions
from django.contrib.auth import views as auth_views



urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('accounts.urls')),
    path('', include('certificates.urls')),
    path('', include('common.urls')),
    path('', include('contacts.urls')),
    path('', include('emails.urls')),
    path('', include('enquiry.urls')),
    path('', include('home.urls')),
    url(r'^login/$', auth_views.LoginView.as_view(), name='login'),
    url(r'^logout/$', auth_views.LogoutView.as_view(), name='logout'),
    path('', include('invoices.urls')),
    path('', include('leads.urls')),
    path('observation/', include('observation.urls')),
    path('', include('master.urls')),
    path('', include('observation.urls')),
    path('', include('opportunity.urls')),
    path('', include('dashboard.urls')),
    path('', include('quotation.urls')),
    path('', include('srf.urls')),
    path('', include('teams.urls')),
    path('', include('workorder.urls')),
    path('', include('instrument.urls')),
    path('', include('uuc.urls')),
    path('', include('procedure.urls')),
    path('', include('revenue.urls')),
    path('', include('job.urls')),
    path('', include('user.urls')),
    path('', include('uncertanity.urls')),

]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

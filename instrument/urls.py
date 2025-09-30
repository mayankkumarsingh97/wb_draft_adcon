from django.urls import path
from django.conf.urls import url
from django.urls import path, re_path

from . import views

app_name = 'instrument'

urlpatterns = [
    # path('clients',views.clients,name="clients"),
    # path('instrumentdashboard', views.instrumentdashboard,name="instrumentdashboard"),
    path('instrumentdashboard', views.instrument_dashboard_test,name="instrumentdashboard"),
    path('addnewinstrumentmaster', views.add_new_instrumentmaster, name="addnewinstrumentmaster"),
    path('updateinstrumentmaster/<int:id>', views.update_instrumentmaster, name="updateinstrumentmaster"),
    path('viewinstrumentmaster/<int:id>', views.view_instrument_master, name="viewinstrumentmaster"),
    path('deleteinstrumentmaster/<int:id>', views.delete_instrument_master, name="deleteinstrumentmaster"),
    path('addequipmentlogbook', views.add_new_equipment_logbook, name="addequipmentlogbook"),
    path('viewequipmentlogbook/<int:id>', views.view_equipment_logbook, name="viewequipmentlogbook"),
    path('deletequipmentlogbook/<int:id>', views.delete_equipment_logbook, name="deletequipmentlogbook"),
    path('addnewinternal_auditplan', views.add_new_internal_auditplan, name="addnewinternal_auditplan"),
    path('viewinternal_auditplan/<int:id>', views.view_internal_auditplan, name="viewinternal_auditplan"),
    path('deleteinternal_auditplan/<int:id>', views.delete_internal_auditplan, name="deleteinternal_auditplan"),
    path('update_auditplan/<int:id>', views.update_internal_auditplan, name="update_auditplan"),
    path('create_intrnalauditnon_conformity', views.create_internalauditnon_conformity, name="create_intrnalauditnon_conformity"),
    path('view_intrnalauditnon_conformity/<int:id>', views.view_internal_auditnon_conformity, name="view_intrnalauditnon_conformity"),
    path('update_intrnalauditnon_conformity/<int:id>', views.update_internal_auditnon_conformity, name="update_intrnalauditnon_conformity"),
    path('delete_intrnalauditnon_conformity/<int:id>', views.delete_internal_auditnon_conformity, name="delete_intrnalauditnon_conformity"),
    path('create_intrnalaudit_obsrecord', views.create_internalaudit_observationrecord, name="create_intrnalaudit_obsrecord"),
    path('view_intrnalaudit_obsrecord/<int:id>', views.view_internalaudit_observationrecord, name="view_intrnalaudit_obsrecord"),
    path('update_intrnalaudit_obsrecord/<int:id>', views.update_internalaudit_observationrecord, name="update_intrnalaudit_obsrecord"),
    path('delete_intrnalaudit_obsrecord/<int:id>', views.delete_internalaudit_observationrecord, name="delete_intrnalaudit_obsrecord"),
    path('new_auditsummary_report', views.create_auditsummary_report, name="new_auditsummary_report"),
    path('view_auditsummary_report/<int:id>', views.view_auditsummary_report, name="view_auditsummary_report"),
    path('update_auditsummary_report/<int:id>', views.update_auditsummary_report, name="update_auditsummary_report"),
    path('delete_auditsummary_report/<int:id>', views.delete_auditsummary_report, name="delete_auditsummary_report"),
path('addInstrument', views.addInstrument, name="addInstrument"),

    ]

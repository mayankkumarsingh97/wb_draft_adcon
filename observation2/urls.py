from django.urls import path
from django.conf.urls import url
from django.urls import path, re_path

from . import views

app_name = 'observation'

urlpatterns = [
    # path('clients',views.clients,name="clients"),

    path('add-observation/<int:id>',views.newObservation,name="newObservation"),
    path('technicaldashboard',views.technicaldashboard,name="technicaldashboard"),
    path('startobservation/<str:material_type>',views.instrumentfolder,name="instrumentfolder"),
    # path('PressureGauge/<int:id>/<str:typeT>',views.pressuregauge,name="pressuregauge"),
    path('DialGauge/<int:id>',views.dialgauge,name="dialgauge"),
    path('update-observation/<int:id>',views.updateobs,name="updateobs"),
    # path('view-observation/<int:id>',views.viewobs,name="viewobs"),
    path('pushto-observation/<int:id>',views.pushtoobservation,name="pushtoobservation"),
    path('viewobservation/<int:id>',views.viewobservation,name="viewobservation"),
    path('etdrafts/<int:id>',views.etdrafts,name="etdrafts"),
    path('prdrafts/<int:id>',views.prdrafts,name="prdrafts"),
    path('approval/<int:id>',views.approval,name="approval"),
    path('reject/<int:id>',views.reject,name="reject"),


path('viewcertificate/<int:id>',views.viewcertificate,name="viewcertificate"),

path('etcertificate/<int:id>',views.etcertificate,name="etcertificate"),
path('prcertificate/<int:id>',views.prcertificate,name="prcertificate"),
path('WBcertificate/<int:id>',views.WBcertificate,name="WBcertificate"),


    # path('delete-observation/<int:id>',views.deleteobservation,name="deleteobservation"),

        path('allocation',views.allocation,name="allocation"),
    path('allocationview/<int:id>',views.allocationview,name="allocationview"),
    # path('Observation-Dashboard',views.observationDashboard,name="observationDashboard"),

path('Observation-Dashboard',views.observationDashboard,name="observationDashboard"),

path('weighingUncertainView',views.weighingUncertainView,name="weighingUncertainView"),
path('weighingBalanceView',views.weighingBalanceView,name="weighingBalanceView"),


        path('prgaugelab',views.prgaugelab,name="prgaugelab"),

            path('approved_observation/<int:id>',views.approved,name="approved_observation"),
path('rejected_observation/<int:id>',views.rejected,name="rejected_observation"),

        path('etUncertainView',views.etUncertainView,name="etUncertainView"),
        path('dimUncertainView',views.dimUncertainView,name="dimUncertainView"),
path('etitemtestView',views.etitemtestView,name="etitemtestView"),
path('dimitemtestView',views.dimitemtestView,name="dimitemtestView"),
path('pressureView',views.pressureView,name="pressureView"),
path('updateet',views.updateet,name="updateet"),
path('moretest/<int:id>',views.moretest,name="moretest"),
path('weightUncertainView',views.weightUncertainView,name="weightUncertainView"),
path('weightitemtestView',views.weightitemtestView,name="weightitemtestView"),
# path('updateobs',views.updateobs,name="updateobs"),


path('updateObservation/<int:id>',views.updateObservation, name="updateObservation"),
path('updateET/<int:id>',views.updateET, name="updateET"),
path('updatedim/<int:id>',views.updatedim, name="updatedim"),
path('updatepre/<int:id>',views.updatepre, name="updatepre"),
path('updateWB/<int:id>',views.updateWB, name="updateWB"),
path('Weightcertificate/<int:id>',views.Weightcertificate, name="Weightcertificate"),
path('updateweight/<int:id>',views.updateweight, name="updateweight"),
path('viewWB/<int:id>',views.viewWB, name="viewWB"),
path('viewWeight/<int:id>',views.viewWeight, name="viewWeight"),



path('PrUncertainView',views.PrUncertainView,name="PrUncertainView"),
path('viewuncertainity/<int:id>',views.viewuncertainity,name="viewuncertainity"),
path('pruncertanitys/<int:id>',views.pruncertanitys,name="pruncertanitys"),
path('etuncertanitys/<int:id>',views.etuncertanitys,name="etuncertanitys"),
path('detailetuncertanitys/<int:id>',views.detailetuncertanitys,name="detailetuncertanitys"),

path('wbUncertanitys/<int:id>',views.wbUncertanitys,name="wbUncertanitys"),
path('weightUncertanitys/<int:id>',views.weightUncertanitys,name="weightUncertanitys"),


path('presureuncertaintest/<int:id>',views.presureuncertaintest,name="presureuncertaintest"),

path('uncertaintybudgeting/<int:id>',views.uncertinitybudgeting, name="uncertinitybudgeting"),
path('digitalmultimeter_certificate/<int:id>',views.digitalmultimeter_certificate, name="digitalmultimeter_certificate"),



    # path('prgaugesite',views.prgaugesite,name="prgaugesite"),
    path('bevelprotractor',views.bevelprotractor,name="bevelprotractor"),
    path('burette',views.burette,name="burette"),
    path('Dial-Gauge-Certificate/<int:id>',views.dialgauge,name="dialgauge"),
    path('digitalcaliper',views.digitalcaliper,name="digitalcaliper"),
    path('digitalmultimeter',views.digitalmultimeter,name="digitalmultimeter"),
    path('digitaltimer',views.digitaltimer,name="digitaltimer"),
    path('digitalmicrometer',views.digitalmicrometer,name="digitalmicrometer"),
    path('mappingresults',views.mappingresults,name="mappingresults"),
    path('mapping',views.mapping,name="mapping"),
    path('micropipette',views.micropipette,name="micropipette"),
    path('ppgaugeSGDG',views.ppgaugeSGDG,name="ppgaugeSGDG"),
    path('ppgauge',views.ppgauge,name="ppgauge"),
    path('poweranalyzer',views.poweranalyzer,name="poweranalyzer"),
    path('rtw',views.rtw,name="rtw"),
    path('stopwatchcalibrator',views.stopwatchcalibrator,name="stopwatchcalibrator"),
    path('stopwatchmedichem',views.stopwatchmedichem,name="stopwatchmedichem"),
    path('testreport',views.testreport,name="testreport"),
    path('veeblock',views.veeblock,name="veeblock"),
    path('viewET/<int:id>',views.viewET, name="viewET"),
    path('viewPr/<int:id>',views.viewPr, name="viewPr"),
    path('viewDIM/<int:id>',views.viewDIM, name="viewDIM"),

    ]

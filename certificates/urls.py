from django.urls import path
from django.conf.urls import url
from django.urls import path, re_path

from . import views

app_name = 'certificates'

urlpatterns = [
    path('prgaugelab',views.prgaugelab,name="prgaugelab"),
    path('Certificate/<int:id>',views.pressurecerti,name="pressurecerti"),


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
    path('certificatedashboard',views.certificatedashboard,name="certificatedashboard"),
    path('addmastercertificate',views.addmastercertificate,name="addmastercertificate"),


]

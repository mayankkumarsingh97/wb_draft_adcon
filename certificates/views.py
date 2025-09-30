

from django.shortcuts import render
from home.models import *

from master.models import *
# Create your views here.
from django.contrib.auth.decorators import login_required
from .models import *
from observation.models import *

monthN = timezone.now().month
yearN  = timezone.now().year
todayN = timezone.now().day
dayN   = timezone.now().day


def prgaugelab(request):
    certi = Certificate.objects.get(id=1)
    context={
    'certi':certi,
    }
    return render(request,"prgaugelab.html",context)




def pressurecerti(request, id):
    certi = Certificate.objects.get(id=id)
    context={
    'certi':certi,
    }
    return render(request,"prgaugesite.html",context)


# def prgaugesite(request):
#
#     context={
#
#     }
#     return render(request,"prgaugesite.html",context)


def bevelprotractor(request):
    context={
    }
    return render(request,"bevelprotractor.html",context)


def burette(request):
    context={

    }
    return render(request,"burette.html",context)

def dialgauge(request, id):
    certi = Certificate.objects.get(id=id)
    print("certi--===----",certi)
    context={
    'certi':certi,
    }
    return render(request,"dialgauge.html",context)

def digitalcaliper(request):
    context={
    }
    return render(request,"digitalcaliper.html",context)

def digitalmultimeter(request):
    context={
    }
    return render(request,"digitalmultimeter.html",context)


def digitaltimer(request):
    context={
    }
    return render(request,"digitaltimer.html",context)

def digitalmicrometer(request):
    context={
    }
    return render(request,"digitalmicrometer.html",context)

def mappingresults(request):
    context={
    }
    return render(request,"mappingresults.html",context)

def mapping(request):
    context={
    }
    return render(request,"mapping.html",context)

def micropipette(request):
    context={
    }
    return render(request,"micropipette.html",context)

def ppgaugeSGDG(request):
    context={
    }
    return render(request,"ppgaugeSGDG.html",context)

def ppgauge(request):
    context={
    }
    return render(request,"ppgauge.html",context)

def poweranalyzer(request):
    context={
    }
    return render(request,"poweranalyzer.html",context)

def rtw(request):
    context={
    }
    return render(request,"rtw.html",context)

def stopwatchcalibrator(request):
    context={
    }
    return render(request,"stopwatchcalibrator.html",context)

def stopwatchmedichem(request):
    context={
    }
    return render(request,"stopwatchmedichem.html",context)

def testreport(request):
    context={
    }
    return render(request,"testreport.html",context)

def veeblock(request):
    context={
    }
    return render(request,"veeblock.html",context)


@login_required
def certificatedashboard(request):
    certi = Observation.objects.all()
    correct_obs = Observation.objects.filter(submit=True, approved=True)
    total_cert = Observation.objects.filter(submit=True).count()
    today_cert = Observation.objects.filter(submit=True, calibrated_on__month=monthN).count()
    recject_cert = Observation.objects.filter(rejected=True).count()
    context = {
        "correct_obs": correct_obs,
        'total_cert': total_cert,
        'recject_cert': recject_cert,
        'today_cert': today_cert,
        'certi': certi
    }
    return render(request, 'certificatedashboard.html', context)


















    # certificate = Certificate.objects.all().order_by('id')
    # certi = Certificate.objects.all().count()
    #
    # cyr = Certificate.objects.filter(created_on__year=yearN).count()
    # cmn = Certificate.objects.filter(created_on__month=monthN).count()
    # upcoming = Observation.objects.filter(calibrated_on__day=todayN).count()
    #
    # satish = []
    # atul = []
    # for item in range(1,monthN+1):
    #     cert =  Certificate.objects.filter(created_on__month=item).count()
    #     satish.append(cert)
    #     atul.append(getsuga[item-1])
    # choices = [20 ,40 ,40 , 80, 60, 50, 100]
    #
    # context={
    #  'certificate':certificate,
    #  'certi':certi,
    #  'satish':satish,
    #  'atul':atul,
    #
    #  'cyr':cyr,
    #  'cmn':cmn,
    #  'upcoming':upcoming,
    # }
    #
    # return render(request,"certificatedashboard.html",context)


def addmastercertificate(request):
    return render(request, 'addmastercertificate.html')
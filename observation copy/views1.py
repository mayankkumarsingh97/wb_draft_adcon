from django.shortcuts import render
from home.models import *
from master.models import *
from certificates.models import *
# Create your views here.
from django.contrib.auth.decorators import login_required
import django.utils.timezone as timezone
from .forms import *
from workorder.models import *
from srf.models import ServiceRequirement, SRFItem
from .models import Observation, etItem, dimobservation
from django.shortcuts import redirect
from django.http import HttpResponse
from .utils import etItemUncertainty, dimItemUncertainty

monthN = timezone.now().month
yearN = timezone.now().year
todayN = timezone.now().day
dayN = timezone.now().day
#
#
# @login_required
# def newObservation(request, id):
#      srfN = SRFItem.objects.get(id=id)
#      print(srfN)
#      print(srfN.srfIt.first())
#      srfNoN = srfN.srfIt.first().srfno
#
#      locN = srfN.srfIt.first().location
#      calN = srfNoN + '/' + str(srfN.id)
#      ref_standardN = srfN.instrument.procedure_master.ref_standard
#      uucForCalibration=srfN.instrument
#      environmental_conditionN = srfN.instrument.procedure_master.environmental_condition_temp
#      data = {'cal_observation_number': calN, 'calibration_performed_at': locN, 'ref_standard': ref_standardN, 'environmental_condition': environmental_conditionN}
#      form = ObservationForm(initial=data)
#      pressD = PressureForm()
#      observIt = etItemForm()
#      observIti = ThermalItemForm()
#
#      Dimension1 = DimensionForm()
#      Weighing1 = WeighingForm()
#      Volumetric1 = VolumetricForm()
#      Thermal1 = ThermalForm()
#      electrothermal = ETForm()
#      tempVar = srfN.instrument.procedure_master.templateT
#      noNeed = srfN.instrument.procedure_master.cycles
#      print(uucForCalibration.material_type)
#
#      context={
#              'form':form,
#              'pressD': pressD,
#              'observIt': observIt,
#              'idn': id,
#              'srfN':srfN,
#              'Dimension1':Dimension1,
#              'Weighing1':Weighing1,
#              'Volumetric1':Volumetric1,
#              'Thermal1':Thermal1,
#              'electrothermal':electrothermal,
#              'tempVar': tempVar,
#              'noNeed': range(noNeed),
#              'uucForCalibration': uucForCalibration
#               # 'idn': id
#          }
#      # if srfN.uucForCalibration.material_type=='dialgauge':
#      #       Dimension1 = DimensionForm()
#      #       context={
#      #                    'form':form,
#      #                    'pressD': pressD,
#      #                    'Dimension1': Dimension1,
#      #                    'idn': id,
#      #                    'srfN':srfN,
#      #                     # 'idn': id
#      #                }
#      # elif srfN.uucForCalibration.material_type=='pressuregauge':
#      #       observIt = pressureForm()
#      #       context={
#      #                    'form':form,
#      #                    'pressD': pressD,
#      #                    'observIt': observIt,
#      #                    'idn': id,
#      #                    'srfN':srfN,
#      #                     # 'idn': id
#      #                }
#      # elif srfN.uucForCalibration.material_type=='Thermal':
#      #       observIti = ThermalItemForm()
#      #       context={
#      #                    'form':form,
#      #                    'pressD': pressD,
#      #                    'observIti': observIti,
#      #                    'idn': id,
#      #                    'srfN':srfN,
#      #                     # 'idn': id
#      #                }
#      # elif srfN.uucForCalibration.material_type=='Dimension':
#      #        Dimension1 = DimensionForm()
#      #        print("Hi")
#      #        context={
#      #                     'form':form,
#      #                     'pressD': pressD,
#      #                     'Dimension1': Dimension1,
#      #                     'idn': id,
#      #                     'srfN':srfN,
#      #                     'uucForCalibration': uucForCalibration
#      #                      # 'idn': id
#      #                 }
#      # elif srfN.uucForCalibration.material_type=='Weighing_Balance':
#      #      Weighing1 = WeighingForm()
#      #      observIt = etItemForm()
#      #      context={
#      #                   'form':form,
#      #                   # 'pressD': pressD,
#      #                   'Weighing1': Weighing1,
#      #                   'idn': id,
#      #                   'srfN':srfN,
#      #                   'uucForCalibration': uucForCalibration,
#      #                   'observIt': observIt
#      #                    # 'idn': id
#      #               }
#      # elif srfN.uucForCalibration.material_type=='Volumertric':
#      #      Volumetric1 = VolumetricForm()
#      #      context={
#      #                     'form':form,
#      #                     'pressD': pressD,
#      #                     'Volumetric1': Volumetric1,
#      #                     'idn': id,
#      #                     'srfN':srfN,
#      #                      # 'idn': id
#      #                 }
#      #
#      # else:
#      #    # elif srfN.uucForCalibration.material_type=='Electro_Techinical':
#      #       electrothermal = ETForm()
#      #       context={
#      #                       'form':form,
#      #                       'pressD': pressD,
#      #                       'electrothermal': electrothermal,
#      #                       'idn': id,
#      #                       'srfN':srfN,
#      #                        # 'idn': id
#      #                   }
#      return render(request,"observation/addobservation.html",context)

choice_i_need = (
    ('mm', 'mm'),
    ('C', 'C'),
    ('Ω', 'Ω'),
    ('mΩ', 'mΩ'),
    ('KΩ', 'KΩ'),
    ('MΩ', 'MΩ'),
    ('A', 'A'),
    ('microns', 'microns'),
    ('kgcm3', 'kgcm3'),
    ('V', 'V'),
    ('mV', 'mV'),
    ('Hz', 'Hz'),
    ('KHz', 'Khz')

)
type_clarification = (
    ('Voltage', 'Voltage'),
    ('AC-Voltage', 'AC-Voltage'),
    ('Resistance', 'Resistance'),
    ('Current', 'Current'),
    ('Frequency', 'frequency'),
    ('Time', 'Time'),
    ('Power', 'Power'),
    ('Power_Factor', 'Power_Factor'),
    ('Capacitance', 'Capacitance'),
    # ('Weight', 'Weight'),
    # ('Weighing_Balance', 'Weighing_Balance'),

)


@login_required
def newObservation(request, id):
    srfN = SRFItem.objects.get(id=id)
    # print(srfN)
    # print(srfN.srfIt.first())
    srfNoN = srfN.srfIt.first().srfno
    unt = choice_i_need
    locN = srfN.srfIt.first().location
    calN = str(srfNoN) + '/' + str(srfN.id)
    ref_standardN = srfN.instrument.procedure_master.ref_standard
    uucForCalibration = srfN.instrument
    environmental_conditionN = srfN.instrument.procedure_master.environmental_condition_temp
    data = {'cal_observation_number': calN, 'calibration_performed_at': locN, 'ref_standard': ref_standardN,
            'environmental_condition': environmental_conditionN}
    form = ObservationForm(initial=data)
    cycles = srfN.instrument.procedure_master.cycles
    if cycles:
        pass
    else:
        cycles = 5
    pressD = PressureForm()
    observIt = etItemForm()
    observIti = ThermalItemForm()

    Dimension1 = DimensionForm()
    Weighing1 = WeighingForm()
    Volumetric1 = VolumetricForm()
    Thermal1 = ThermalForm()
    electrothermal = ETForm()
    tempVar = srfN.instrument.procedure_master.templateT
    noNeed = srfN.instrument.procedure_master.cycles
    print(uucForCalibration.material_type)

    context = {
        'form': form,
        'pressD': pressD,
        'observIt': observIt,
        'idn': id,
        'srfN': srfN,
        'Dimension1': Dimension1,
        'Weighing1': Weighing1,
        'Volumetric1': Volumetric1,
        'Thermal1': Thermal1,
        'electrothermal': electrothermal,
        'tempVar': tempVar,
        'noNeed': range(noNeed),
        'uucForCalibration': uucForCalibration,
        'cycles': cycles,
        'choice_i_need': choice_i_need,
        'type_clarification': type_clarification
        # 'idn': id
    }
    # if srfN.uucForCalibration.material_type=='dialgauge':
    #       Dimension1 = DimensionForm()
    #       context={
    #                    'form':form,
    #                    'pressD': pressD,
    #                    'Dimension1': Dimension1,
    #                    'idn': id,
    #                    'srfN':srfN,
    #                     # 'idn': id
    #                }
    # elif srfN.uucForCalibration.material_type=='pressuregauge':
    #       observIt = pressureForm()
    #       context={
    #                    'form':form,
    #                    'pressD': pressD,
    #                    'observIt': observIt,
    #                    'idn': id,
    #                    'srfN':srfN,
    #                     # 'idn': id
    #                }
    # elif srfN.uucForCalibration.material_type=='Thermal':
    #       observIti = ThermalItemForm()
    #       context={
    #                    'form':form,
    #                    'pressD': pressD,
    #                    'observIti': observIti,
    #                    'idn': id,
    #                    'srfN':srfN,
    #                     # 'idn': id
    #                }
    # elif srfN.uucForCalibration.material_type=='Dimension':
    #        Dimension1 = DimensionForm()
    #        print("Hi")
    #        context={
    #                     'form':form,
    #                     'pressD': pressD,
    #                     'Dimension1': Dimension1,
    #                     'idn': id,
    #                     'srfN':srfN,
    #                     'uucForCalibration': uucForCalibration
    #                      # 'idn': id
    #                 }
    # elif srfN.uucForCalibration.material_type=='Weighing_Balance':
    #      Weighing1 = WeighingForm()
    #      observIt = etItemForm()
    #      context={
    #                   'form':form,
    #                   # 'pressD': pressD,
    #                   'Weighing1': Weighing1,
    #                   'idn': id,
    #                   'srfN':srfN,
    #                   'uucForCalibration': uucForCalibration,
    #                   'observIt': observIt
    #                    # 'idn': id
    #               }
    # elif srfN.uucForCalibration.material_type=='Volumertric':
    #      Volumetric1 = VolumetricForm()
    #      context={
    #                     'form':form,
    #                     'pressD': pressD,
    #                     'Volumetric1': Volumetric1,
    #                     'idn': id,
    #                     'srfN':srfN,
    #                      # 'idn': id
    #                 }
    #
    # else:
    #    # elif srfN.uucForCalibration.material_type=='Electro_Techinical':
    #       electrothermal = ETForm()
    #       context={
    #                       'form':form,
    #                       'pressD': pressD,
    #                       'electrothermal': electrothermal,
    #                       'idn': id,
    #                       'srfN':srfN,
    #                        # 'idn': id
    #                   }
    return render(request, "observation/addobservation.html", context)


@login_required
def updateobs(request, id):
    srfN = Observation.objects.get(id=id)
    print(srfN)
    print(srfN.uucForCalibration.material_type)
    uucForCalibration = srfN.uucForCalibration
    form = ObservationForm(instance=srfN)
    context = {
        'form': form,
        # 'pressD': pressD,

        'idn': id,
        'srfN': srfN,
        # 'idn': id
    }
    if srfN.uucForCalibration.material_type == 'dialgauge':
        Dimension1 = DimensionForm()
        context = {
            'form': form,
            'pressD': pressD,
            'Dimension1': Dimension1,
            'idn': id,
            'srfN': srfN,
            # 'idn': id
        }
    elif srfN.uucForCalibration.material_type == 'pressuregauge':
        observIt = pressureForm()
        context = {
            'form': form,
            'pressD': pressD,
            'observIt': observIt,
            'idn': id,
            'srfN': srfN,
            # 'idn': id
        }
    elif srfN.uucForCalibration.material_type == 'Thermal':
        observIti = ThermalItemForm()
        context = {
            'form': form,
            'pressD': pressD,
            'observIti': observIti,
            'idn': id,
            'srfN': srfN,
            # 'idn': id
        }
    elif srfN.uucForCalibration.material_type == 'Dimension':
        Dimension1 = DimensionForm()
        print("Hi")
        context = {
            'form': form,
            'pressD': pressD,
            'Dimension1': Dimension1,
            'idn': id,
            'srfN': srfN,
            'uucForCalibration': uucForCalibration
            # 'idn': id
        }
    elif srfN.uucForCalibration.material_type == 'Weighing_Balance':
        Weighing1 = WeighingForm()
        context = {
            'form': form,
            # 'pressD': pressD,
            'Weighing1': Weighing1,
            'idn': id,
            'srfN': srfN,
            'uucForCalibration': uucForCalibration
            # 'idn': id
        }
    elif srfN.uucForCalibration.material_type == 'Volumertric':
        Volumetric1 = VolumetricForm()
        context = {
            'form': form,
            'pressD': pressD,
            'Volumetric1': Volumetric1,
            'idn': id,
            'srfN': srfN,
            # 'idn': id
        }

    else:
        # elif srfN.uucForCalibration.material_type=='Electro_Techinical':
        electrothermal = ETForm()
        context = {
            'form': form,
            'pressD': pressD,
            'electrothermal': electrothermal,
            'idn': id,
            'srfN': srfN,
            # 'idn': id
        }

    return render(request, "updateobs.html", context)


@login_required
def viewobs(request, id):
    srfN = Observation.objects.get(id=id)
    print(srfN)
    print(srfN.uucForCalibration.material_type)
    uucForCalibration = srfN.uucForCalibration
    form = ObservationForm(instance=srfN)
    context = {
        'form': form,
        # 'pressD': pressD,

        'idn': id,
        'srfN': srfN,
        # 'idn': id
    }
    if srfN.uucForCalibration.material_type == 'dialgauge':
        Dimension1 = DimensionForm()
        context = {
            'form': form,
            'pressD': pressD,
            'Dimension1': Dimension1,
            'idn': id,
            'srfN': srfN,
            # 'idn': id
        }
    elif srfN.uucForCalibration.material_type == 'pressuregauge':
        observIt = pressureForm()
        context = {
            'form': form,
            'pressD': pressD,
            'observIt': observIt,
            'idn': id,
            'srfN': srfN,
            # 'idn': id
        }
    elif srfN.uucForCalibration.material_type == 'Thermal':
        observIti = ThermalItemForm()
        context = {
            'form': form,
            'pressD': pressD,
            'observIti': observIti,
            'idn': id,
            'srfN': srfN,
            # 'idn': id
        }
    elif srfN.uucForCalibration.material_type == 'Dimension':
        Dimension1 = DimensionForm()
        print("Hi")
        context = {
            'form': form,
            'pressD': pressD,
            'Dimension1': Dimension1,
            'idn': id,
            'srfN': srfN,
            'uucForCalibration': uucForCalibration
            # 'idn': id
        }
    elif srfN.uucForCalibration.material_type == 'Weighing_Balance':
        Weighing1 = WeighingForm()
        context = {
            'form': form,
            # 'pressD': pressD,
            'Weighing1': Weighing1,
            'idn': id,
            'srfN': srfN,
            'uucForCalibration': uucForCalibration
            # 'idn': id
        }
    elif srfN.uucForCalibration.material_type == 'Volumertric':
        Volumetric1 = VolumetricForm()
        context = {
            'form': form,
            'pressD': pressD,
            'Volumetric1': Volumetric1,
            'idn': id,
            'srfN': srfN,
            # 'idn': id
        }

    else:
        # elif srfN.uucForCalibration.material_type=='Electro_Techinical':
        electrothermal = ETForm()
        context = {
            'form': form,
            'pressD': pressD,
            'electrothermal': electrothermal,
            'idn': id,
            'srfN': srfN,
            # 'idn': id
        }
    return render(request, "viewobs.html", context)


def approveobs(request, id):
    abc = Observation.objects.get(id=id)
    abc.checked_by = request.user
    abc.save()
    Certificate.objects.create(draft=abc)
    return redirect('home:dashboard')


def prgaugelab(request):
    certi = Certificate.objects.get(id=1)
    context = {
        'certi': certi,
    }
    return render(request, "prgaugelab.html", context)


def pressurecerti(request, id):
    certi = Certificate.objects.get(id=id)
    context = {
        'certi': certi,
    }
    return render(request, "prgaugesite.html", context)


# def prgaugesite(request):
#
#     context={
#
#     }
#     return render(request,"prgaugesite.html",context)


def bevelprotractor(request):
    context = {
    }
    return render(request, "bevelprotractor.html", context)


def burette(request):
    context = {
    }
    return render(request, "burette.html", context)


def dialgauge(request, id):
    certi = Certificate.objects.get(id=id)
    print("certi--===----", certi)
    context = {
        'certi': certi,
    }
    return render(request, "dialgauge.html", context)


def digitalcaliper(request):
    context = {
    }
    return render(request, "digitalcaliper.html", context)


def digitalmultimeter(request):
    context = {
    }
    return render(request, "digitalmultimeter.html", context)


def digitaltimer(request):
    context = {
    }
    return render(request, "digitaltimer.html", context)


def digitalmicrometer(request):
    context = {
    }
    return render(request, "digitalmicrometer.html", context)


def mappingresults(request):
    context = {
    }
    return render(request, "mappingresults.html", context)


def mapping(request):
    context = {
    }
    return render(request, "mapping.html", context)


def micropipette(request):
    context = {
    }
    return render(request, "micropipette.html", context)


def ppgaugeSGDG(request):
    context = {
    }
    return render(request, "ppgaugeSGDG.html", context)


def ppgauge(request):
    context = {
    }
    return render(request, "ppgauge.html", context)


def poweranalyzer(request):
    context = {
    }
    return render(request, "poweranalyzer.html", context)


def rtw(request):
    context = {
    }
    return render(request, "rtw.html", context)


def stopwatchcalibrator(request):
    context = {
    }
    return render(request, "stopwatchcalibrator.html", context)


def stopwatchmedichem(request):
    context = {
    }
    return render(request, "stopwatchmedichem.html", context)


def testreport(request):
    context = {
    }
    return render(request, "testreport.html", context)


def veeblock(request):
    context = {
    }
    return render(request, "veeblock.html", context)


@login_required
def pushtoobservation(request, id):
    srf = ServiceRequirement.objects.get(id=id)
    srf.status = "Pending"

    srf.save()
    for item in srf.instrument.all():
        srfitem = SRFItem.objects.get(id=item.id)
        observation = Observation.objects.create()
        observation.cal_observation_number = 'PMM/' + str(srfitem.job_no)
        observation.uucForCalibration = srfitem.instrument
        # observation.parent_srf=srf
        observation.parent_srf = srfitem
        # observation.job =
    srf.adderess = str(working.account.billing_address_line) + " " + str(working.account.billing_street) + " " + str(
        working.account.billing_city) + " " + str(working.account.billing_state) + " " + str(
        working.account.billing_postcode) + " " + str(working.account.billing_country)
    srf.status = "New"
    srf.save()
    for item in working.quotation.quotationItem.all():
        for i in range(0, int(item.qty)):
            jb_no = i + 1
            srfitem = SRFItem.objects.create(job_no=jb_no)
            srfitem.instrument.add(item.itemName)
            # print(srf)
            srf.instrument.add(srfitem)
            srf.save()
    # confirmationmail(request)
    # team = Teams.objects.get(name="Manager")
    # if workingorder.objects.get(company_name=opportunity.name,qoutation_app=True,assigned_to = team,quotation=quotation):
    #     pass
    # else:
    #     working = workingorder.objects.create(company_name=opportunity.name,qoutation_app=True,assigned_to = team,quotation=quotation)
    return redirect('srf:updateSRF', srf.id)


@login_required
def allocationview(request, id):
    working = ServiceRequirement.objects.get(id=id)
    empView = User.objects.all()
    myArr = []

    for item in empView:
        newdDict = {}
        newdDict['first_name'] = item.first_name
        newdDict['last_name'] = item.last_name
        newdDict['id'] = item.id
        newdDict['bool'] = False

        arrayNeed = []
        countT = 0
        for items in item.work_assigned_to.all():
            arrayNeed.append(items)
            newdDict['bool'] = True
            countT += items.wo_item.count()

        newdDict['countH'] = countT
        newdDict['works'] = arrayNeed
        myArr.append(newdDict)

    print(myArr)
    if request.method == "POST":
        assignee = request.POST.getlist('arrayOI')
        allvalue = request.POST.getlist('arrayOI[]')
        working.assigned_to.clear()
        for item in allvalue:
            kook = User.objects.get(id=int(item))

            working.assigned_to.add(kook)
            working.save()
    context = {
        "working": working,
        'empView': empView,
        'myArr': myArr
    }
    return render(request, "allocation/allocationview.html", context)


@login_required
def allocation(request):
    working = workingorder.objects.filter(location='On Site', assigned_to__isnull=True)
    work = workingorder.objects.filter(location='Lab', assigned_to__isnull=True)

    service = ServiceRequirement.objects.filter(assigned_to=None)
    to_be_deleted = []
    to_be_deleted2 = []
    for items in working:
        try:
            if items.job.srf.is_observed() == False:
                to_be_deleted.append(items.id)
        except:
            pass

    working.filter(id__in=to_be_deleted).delete()

    for item in work:
        try:
            if items.job.srf.is_observed() == False:
                to_be_deleted2.append(items.id)
        except:
            pass

    work.filter(id__in=to_be_deleted2).delete()

    context = {
        'working': working,
        'work': work,
        'service': service,

    }
    return render(request, "allocation/allocation.html", context)


def observationDashboard(request):
    newtest = Observation.objects.all()
    srfItemN = SRFItem.objects.filter(srfIt__created_on__month=monthN, is_observed=False)
    to_be_deleted = []
    for item in srfItemN:
        if item.srfIt.first().srfno == None:
            to_be_deleted.append(item.id)
    # srfItemN.filter(id__in=to_be_deleted).delete()
    # products = product.objects.all().order_by('-id')[:6]
    srfItemS = SRFItem.objects.filter(is_observed=False).order_by('id')[:6]
    yest = timezone.now().day - 1
    srfYest = SRFItem.objects.filter(srfIt__created_on__day=yest, is_observed=False)
    srfTod = SRFItem.objects.filter(srfIt__created_on__day=dayN, is_observed=False)
    srfTodC = srfTod.count()
    srfYestC = srfYest.count()

    srfItemNC = srfItemN.count()

    context = {
        'srfItemN': srfItemN,
        'srfItemS': srfItemS,
        'srfItemNC': srfItemNC,
        'srfYest': srfYest,
        'srfYestC': srfYestC,
        'srfTod': srfTod,
        'srfTodC': srfTodC,
        'newtest': newtest
        # 'form': form
    }

    return render(request, 'observation/observationdashboard.html', context)


import json
from django.views.decorators.csrf import csrf_exempt


@csrf_exempt
def etUncertainView(request):
    if request.method == "POST":
        duc_id = request.POST.get('duc_id')
        lc_duc = request.POST.get('lc_duc')
        lc_duc_unit = request.POST.get('lc_duc_unit')
        lc_duc_unit_parameter = request.POST.get('lc_duc_unit_parameter')
        cal_point = request.POST.get('cal_point')
        cal_point_unit = request.POST.get('cal_point_unit')
        obs_point_unit = request.POST.get('obs_point_unit')
        obs1 = request.POST.get('obs1')
        obs2 = request.POST.get('obs2')
        obs3 = request.POST.get('obs3')
        obs4 = request.POST.get('obs4')
        obs5 = request.POST.get('obs5')
        print("OOOOOOOOOOOOOOOOOOOOOOOO")
        abc = None
        if obs1 != '':
            abc = etItemUncertainty(duc_id, lc_duc, lc_duc_unit_parameter, cal_point, cal_point_unit, obs_point_unit,
                                    obs1, obs2, obs3, obs4, obs5)

    print(json.dumps(abc))
    return HttpResponse(json.dumps(abc))


@csrf_exempt
def dimUncertainView(request):
    if request.method == "POST":
        duc_id = request.POST.get('duc_id')
        lc_duc = request.POST.get('lc_duc')
        rangeP = request.POST.get('range')
        lc_duc_unit = request.POST.get('lc_duc_unit')
        lc_duc_unit_parameter = request.POST.get('lc_duc_unit_parameter')
        cal_point = request.POST.get('cal_point')
        cal_point_unit = request.POST.get('cal_point_unit')
        obs_point_unit = request.POST.get('obs_point_unit')
        obs1 = request.POST.get('obs1')
        obs2 = request.POST.get('obs2')
        obs3 = request.POST.get('obs3')
        obs4 = request.POST.get('obs4')
        obs5 = request.POST.get('obs5')
        tempP = request.POST.get('tempP')
        least_count = request.POST.get('least_count')
        print(rangeP)
        abc = None
        if obs1 != '':
            abc = dimItemUncertainty(duc_id, lc_duc, lc_duc_unit_parameter, cal_point, cal_point_unit, obs_point_unit,
                                     obs1, obs2, obs3, obs4, obs5, rangeP, tempP, least_count)

    print(json.dumps(abc))
    return HttpResponse(json.dumps(abc))


@csrf_exempt
def etitemsave(request):
    if request.method == "POST":
        duc_id = request.POST.get('duc_id')
        lc_duc = request.POST.get('lc_duc')
        lc_duc_unit = request.POST.get('lc_duc_unit')
        lc_duc_unit_parameter = request.POST.get('lc_duc_unit_parameter')
        cal_point = request.POST.get('cal_point')
        cal_point_unit = request.POST.get('cal_point_unit')
        obs_point_unit = request.POST.get('obs_point_unit')
        obs1 = request.POST.get('obs1')
        obs2 = request.POST.get('obs2')
        obs3 = request.POST.get('obs3')
        obs4 = request.POST.get('obs4')
        obs5 = request.POST.get('obs5')

        abc = None
        if obs1 != '':
            abc = etItem(duc_id, lc_duc, lc_duc_unit_parameter, cal_point, cal_point_unit, obs_point_unit, obs1, obs2,
                         obs3, obs4, obs5)

    print(json.dumps(abc))
    return HttpResponse(json.dumps(abc))


@csrf_exempt
def dimitemsave(request):
    if request.method == "POST":
        duc_id = request.POST.get('duc_id')
        lc_duc = request.POST.get('lc_duc')
        rangeP = request.POST.get('range')
        lc_duc_unit = request.POST.get('lc_duc_unit')
        lc_duc_unit_parameter = request.POST.get('lc_duc_unit_parameter')
        cal_point = request.POST.get('cal_point')
        cal_point_unit = request.POST.get('cal_point_unit')
        obs_point_unit = request.POST.get('obs_point_unit')
        obs1 = request.POST.get('obs1')
        obs2 = request.POST.get('obs2')
        obs3 = request.POST.get('obs3')
        obs4 = request.POST.get('obs4')
        obs5 = request.POST.get('obs5')
        tempP = request.POST.get('tempP')
        least_count = request.POST.get('least_count')

        abc = None
        if obs1 != '':
            abc = etItem(duc_id, lc_duc, lc_duc_unit_parameter, cal_point, cal_point_unit, obs_point_unit, obs1, obs2,
                         obs3, obs4, obs5, rangeP, tempP, least_count)

    print(json.dumps(abc))
    return HttpResponse(json.dumps(abc))


import os

# Build paths inside the project like this: os.path.join(BASE_DIR, ...)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from django.conf import settings
from dashboard.models import *
from django.core.files.storage import FileSystemStorage
from django.http import HttpResponse
from django.template.loader import render_to_string
# from weasyprint import HTML
from django.templatetags.static import static
import base64


@csrf_exempt
def etitemtestView(request):
    if request.method == "POST":
        sfn_id = request.POST.get('sfn_id')
        id_calibration_performed_at = request.POST.get('id_calibration_performed_at')
        cal_observation_no = request.POST.get('cal_observation_no')
        remarks = request.POST.get('remarks')

        allvalue = request.POST.getlist('arrayOID[]')
        allvalue = json.loads(allvalue[0])

        srfItN = SRFItem.objects.get(id=sfn_id)
        obsIt = Observation.objects.create(parent_srf=srfItN, cal_observation_number=cal_observation_no)
        obsIt.uucForCalibration = srfItN.instrument
        # obsIt.save()

        etObsIt = etobservation.objects.create(observation=obsIt, calibratedBy=request.user, remarks=remarks)
        print("i am here")
        print(allvalue)

        for item in allvalue:
            # print(item)

            # fullNo = int(item['itemName'])
            instr = etItem.objects.create(instrument=UUCMaster.objects.get(id=srfItN.instrument.id))

            instr.job_no = item['sn']

            if item.get('cal_point'):
                print(item['cal_point'])
                instr.nominal_value = item['cal_point']

            if item.get('value_on'):
                instr.value_on = item['value_on']
            if item.get('obs1'):
                instr.observation_1 = item['obs1']
            if item.get('obs2'):
                instr.observation_2 = item['obs2']
            if item.get('obs3'):
                instr.observation_3 = item['obs3']
            if item.get('obs4'):
                instr.observation_4 = item['obs4']
            if item.get('obs5'):
                instr.observation_5 = item['obs5']
            if item.get('lc_duc'):
                instr.least_count = item['lc_duc']
            if item.get('lc_duc_unit_parameter'):
                instr.type = item['lc_duc_unit_parameter']
            if item.get('duc_id'):
                instr.duc_id = item['duc_id']
            if item.get('cal_point_unit'):
                instr.calculation_unit = item['cal_point_unit']

            if item.get('cal_point_unit'):
                instr.calculation_unit = item['cal_point_unit']
            if item.get('cal_point_unit'):
                instr.calculation_unit = item['cal_point_unit']

            instr.save()
            etObsIt.etItem.add(instr)
            etObsIt.save()

        etObsIt.save()
        id = instr.pk

        myLC = etObsIt.etItem.all().values('least_count').distinct()
        abc = myLC.count()
        lc_val = None
        if abc == 1:
            lc_val = myLC.first()
            lc_val = lc_val['least_count']

        else:
            lc_val = 'Multiple'

        rh1 = etObsIt.rh1
        rh2 = etObsIt.rh2
        rh3 = etObsIt.rh3

        if rh1 != None:
            itemNeed = (float(rh1) + float(rh2) + float(rh3))
            itemNeed = round(itemNeed, 2)
            avgRh = itemNeed / 3
        else:
            avgRh = " "

        context2 = {
            'newtest': obsIt,
            'newtest2': etObsIt.etItem.all(),
            'lc_val': lc_val,
            'avgTemp': etObsIt.temp4,
            'avgRh': avgRh,
        }

        image1 = os.path.join(BASE_DIR, 'static') + 'img/quotation/main_logo.png'
        html_string = render_to_string('observation/test.html', context2)

        html = HTML(string=html_string, base_url=request.build_absolute_uri())
        abc1 = static('css/css.css')
        loc = settings.MEDIA_ROOT
        n = random.randint(1, 9999999999)

        loc2 = loc + '/observation/' + str(n) + '.pdf'
        html.write_pdf(target=loc2, stylesheets=['https://fonts.googleapis.com/css?family=Poppins:300,400,500,600,700',
                                                 'http://127.0.0.1:8000/static/css/css.css']);

        m = etObsIt.etItem.all().values('type').distinct()
        parameters = []
        for a in m:
            parameter = a['type']
            parameters.append(parameter)

        context3 = {
            'newtest': obsIt,
            'parameters': parameters,
        }

        html_string2 = render_to_string('observation/uncertainitybudgeting.html', context3)
        html = HTML(string=html_string2, base_url=request.build_absolute_uri())
        n = random.randint(1, 9999999999)
        loc23 = loc + '/observation/uncertaintybudgeting/' + str(n) + '.pdf'
        html.write_pdf(target=loc23, stylesheets=['https://fonts.googleapis.com/css?family=Poppins:300,400,500,600,700',
                                                  'http://127.0.0.1:8000/static/css/css.css']);

        calibratedBy = etObsIt.calibratedBy
        context4 = {
            'newtest': obsIt,
            'lc_val': lc_val,
            'my_parameter_list': parameters,
            'etitemslist': etObsIt.etItem.all(),
            'calibratedBy': calibratedBy.username,
        }

        html_string3 = render_to_string('observation/etDraft.html', context4)
        html = HTML(string=html_string3, base_url=request.build_absolute_uri())
        n = random.randint(1, 9999999999)
        loc234 = loc + '/observation/draft/' + str(n) + '.pdf'
        html.write_pdf(target=loc234,
                       stylesheets=['https://fonts.googleapis.com/css?family=Poppins:300,400,500,600,700',
                                    'http://127.0.0.1:8000/static/css/css.css']);

        obsIt.certificate = loc2
        obsIt.uncertaintybudget = loc23
        obsIt.uncertainty = loc234

        obsIt.save()

        return render(request, 'observation/test.html', context2)


@csrf_exempt
def dimitemtestView(request):
    if request.method == "POST":
        sfn_id = request.POST.get('sfn_id')
        id_calibration_performed_at = request.POST.get('id_calibration_performed_at')
        cal_observation_no = request.POST.get('cal_observation_no')
        remarks = request.POST.get('remarks')

        allvalue = request.POST.getlist('arrayOID[]')
        print(allvalue, "gfhfgfghfg")
        allvalue = json.loads(allvalue[0])

        srfItN = SRFItem.objects.get(id=sfn_id)
        obsIt = Observation.objects.create(parent_srf=srfItN, cal_observation_number=cal_observation_no)
        obsIt.uucForCalibration = srfItN.instrument
        obsIt.save()

        etObsIt = dimobservation.objects.create(observation=obsIt, calibratedBy=request.user, remarks=remarks)
        print("i am here")
        print(allvalue)

        for item in allvalue:
            # print(item)

            # fullNo = int(item['itemName'])
            instr = dimItem.objects.create(instrument=UUCMaster.objects.get(id=srfItN.instrument.id))

            instr.job_no = item['sn']

            if item.get('cal_point'):
                print(item['cal_point'])
                instr.nominal_value = item['cal_point']

            if item.get('value_on'):
                instr.value_on = item['value_on']
            if item.get('obs1'):
                instr.observation_1 = item['obs1']
            if item.get('obs2'):
                instr.observation_2 = item['obs2']
            if item.get('obs3'):
                instr.observation_3 = item['obs3']
            if item.get('obs4'):
                instr.observation_4 = item['obs4']
            if item.get('obs5'):
                instr.observation_5 = item['obs5']
            if item.get('least_count'):
                instr.least_count = item['least_count']
            if item.get('lc_duc_unit_parameter'):
                instr.type = item['lc_duc_unit_parameter']
            if item.get('rangeP'):
                instr.type = item['rangeP']

            if item.get('duc_id'):
                instr.duc_id = item['duc_id']
            if item.get('cal_point_unit'):
                instr.calculation_unit = item['cal_point_unit']

            if item.get('cal_point_unit'):
                instr.calculation_unit = item['cal_point_unit']
            if item.get('cal_point_unit'):
                instr.calculation_unit = item['cal_point_unit']

            instr.save()
            etObsIt.dimItem.add(instr)
            etObsIt.save()

        etObsIt.save()

        id = instr.pk

        print(id, "id sent")

        return redirect('observation:moretest', id)


@csrf_exempt
def moretest(request, id):
    newtest = Observation.objects.get(id=id)
    newtest2 = etItem.objects.all()
    # new_val = etobservation.objects.filter(observation=newtest).temp4.values()
    avgTemp = newtest.et_observation.first().temp4

    rh1 = newtest.et_observation.first().rh1
    rh2 = newtest.et_observation.first().rh2
    rh3 = newtest.et_observation.first().rh3

    if rh1 != None:
        itemNeed = (float(rh1) + float(rh2) + float(rh3))
        itemNeed = round(itemNeed, 2)
        avgRh = itemNeed / 3
    else:
        avgRh = " "

    myLC = newtest.et_observation.first().etItem.all().values('least_count').distinct()
    abc = myLC.count()
    lc_val = None
    if abc == 1:
        lc_val = myLC.first()
        lc_val = lc_val['least_count']

    else:
        lc_val = 'Multiple'
    print("Hello ", myLC)

    context = {
        'newtest': newtest,
        'newtest2': newtest2,
        'lc_val': lc_val,
        'avgTemp': avgTemp,
        'avgRh': avgRh,
    }

    return render(request, 'observation/test.html', context)


def uncertinitybudgeting(request, id):
    newtest = Observation.objects.get(id=id)
    newtest2 = etItem.objects.all()

    context = {
        'newtest': newtest,

    }

    return render(request, 'observation/uncertainitybudgeting.html', context)


def digitalmultimeter_certificate(request, id):
    newtest = Observation.objects.get(id=id)

    myLC = newtest.et_observation.first().etItem.all().values('least_count').distinct()
    abc = myLC.count()
    lc_val = None
    if abc == 1:
        lc_val = myLC.first()
        lc_val = lc_val['least_count']

    else:
        lc_val = 'Multiple'

    r = newtest.et_observation.first().etItem.all().values()
    etitemslist = newtest.et_observation.first().etItem.all().values()

    print(etitemslist)
    m = newtest.et_observation.first().etItem.all().values('type').distinct()

    my_parameter_list = []
    for a in m:
        parameter = a['type']
        my_parameter_list.append(parameter)

    # dicts = {}
    # for i in m:
    #     l = i['type']
    #     mylist = []
    #     for j in r:
    #         h = j['type']
    #         if l==h:
    #             mylist.append(j)
    #         dicts[l] = mylist

    # print(dicts)

    context = {
        'newtest': newtest,
        'lc_val': lc_val,
        # 'dicts' : dicts,
        'my_parameter_list': my_parameter_list,
        'etitemslist': etitemslist,

    }
    return render(request, 'observation/digitalmultimeter.html', context)


@csrf_exempt
def etitemtestView(request):
    if request.method == "POST":
        sfn_id = request.POST.get('sfn_id')
        id_calibration_performed_at = request.POST.get('id_calibration_performed_at')
        cal_observation_no = request.POST.get('cal_observation_no')
        remarks = request.POST.get('remarks')

        allvalue = request.POST.getlist('arrayOID[]')
        allvalue = json.loads(allvalue[0])

        srfItN = SRFItem.objects.get(id=sfn_id)
        obsIt = Observation.objects.create(parent_srf=srfItN, cal_observation_number=cal_observation_no)
        obsIt.uucForCalibration = srfItN.instrument
        # obsIt.save()

        etObsIt = etobservation.objects.create(observation=obsIt, calibratedBy=request.user, remarks=remarks)
        print("i am here")
        print(allvalue)

        for item in allvalue:
            # print(item)

            # fullNo = int(item['itemName'])
            instr = etItem.objects.create(instrument=UUCMaster.objects.get(id=srfItN.instrument.id))

            instr.job_no = item['sn']

            if item.get('cal_point'):
                print(item['cal_point'])
                instr.nominal_value = item['cal_point']

            if item.get('value_on'):
                instr.value_on = item['value_on']
            if item.get('obs1'):
                instr.observation_1 = item['obs1']
            if item.get('obs2'):
                instr.observation_2 = item['obs2']
            if item.get('obs3'):
                instr.observation_3 = item['obs3']
            if item.get('obs4'):
                instr.observation_4 = item['obs4']
            if item.get('obs5'):
                instr.observation_5 = item['obs5']
            if item.get('lc_duc'):
                instr.least_count = item['lc_duc']
            if item.get('lc_duc_unit_parameter'):
                instr.type = item['lc_duc_unit_parameter']
            if item.get('duc_id'):
                instr.duc_id = item['duc_id']
            if item.get('cal_point_unit'):
                instr.calculation_unit = item['cal_point_unit']

            if item.get('cal_point_unit'):
                instr.calculation_unit = item['cal_point_unit']
            if item.get('cal_point_unit'):
                instr.calculation_unit = item['cal_point_unit']

            instr.save()
            etObsIt.etItem.add(instr)
            etObsIt.save()

        etObsIt.save()
        id = instr.pk

        myLC = etObsIt.etItem.all().values('least_count').distinct()
        abc = myLC.count()
        lc_val = None
        if abc == 1:
            lc_val = myLC.first()
            lc_val = lc_val['least_count']

        else:
            lc_val = 'Multiple'

        rh1 = etObsIt.rh1
        rh2 = etObsIt.rh2
        rh3 = etObsIt.rh3

        if rh1 != None:
            itemNeed = (float(rh1) + float(rh2) + float(rh3))
            itemNeed = round(itemNeed, 2)
            avgRh = itemNeed / 3
        else:
            avgRh = " "

        context2 = {
            'newtest': obsIt,
            'newtest2': etObsIt.etItem.all(),
            'lc_val': lc_val,
            'avgTemp': etObsIt.temp4,
            'avgRh': avgRh,
        }

        image1 = os.path.join(BASE_DIR, 'static') + 'img/quotation/main_logo.png'
        html_string = render_to_string('observation/test.html', context2)

        html = HTML(string=html_string, base_url=request.build_absolute_uri())
        abc1 = static('css/css.css')
        loc = settings.MEDIA_ROOT
        n = random.randint(1, 9999999999)

        loc2 = loc + '/observation/' + str(n) + '.pdf'
        html.write_pdf(target=loc2, stylesheets=['https://fonts.googleapis.com/css?family=Poppins:300,400,500,600,700',
                                                 'http://127.0.0.1:8000/static/css/css.css']);

        m = etObsIt.etItem.all().values('type').distinct()
        parameters = []
        for a in m:
            parameter = a['type']
            parameters.append(parameter)

        context3 = {
            'newtest': obsIt,
            'parameters': parameters,
        }

        html_string2 = render_to_string('observation/uncertainitybudgeting.html', context3)
        html = HTML(string=html_string2, base_url=request.build_absolute_uri())
        n = random.randint(1, 9999999999)
        loc23 = loc + '/observation/uncertaintybudgeting/' + str(n) + '.pdf'
        html.write_pdf(target=loc23, stylesheets=['https://fonts.googleapis.com/css?family=Poppins:300,400,500,600,700',
                                                  'http://127.0.0.1:8000/static/css/css.css']);

        calibratedBy = etObsIt.calibratedBy
        context4 = {
            'newtest': obsIt,
            'lc_val': lc_val,
            'my_parameter_list': parameters,
            'etitemslist': etObsIt.etItem.all(),
            'calibratedBy': calibratedBy.username,
        }

        html_string3 = render_to_string('observation/etDraft.html', context4)
        html = HTML(string=html_string3, base_url=request.build_absolute_uri())
        n = random.randint(1, 9999999999)
        loc234 = loc + '/observation/draft/' + str(n) + '.pdf'
        html.write_pdf(target=loc234,
                       stylesheets=['https://fonts.googleapis.com/css?family=Poppins:300,400,500,600,700',
                                    'http://127.0.0.1:8000/static/css/css.css']);

        obsIt.certificate = loc2
        obsIt.uncertaintybudget = loc23
        obsIt.uncertainty = loc234

        obsIt.save()

        return render(request, 'observation/test.html', context2)


@csrf_exempt
def pressureView(request):
    if request.method == "POST":
        sfn_id = request.POST.get('sfn_id')
        id_calibration_performed_at = request.POST.get('id_calibration_performed_at')
        cal_observation_no = request.POST.get('cal_observation_no')
        remarks = request.POST.get('remarks')

        allvalue = request.POST.getlist('arrayOID[]')
        allvalue = json.loads(allvalue[0])

        srfItN = SRFItem.objects.get(id=sfn_id)

        obsIt = Observation.objects.create(parent_srf=srfItN, cal_observation_number=cal_observation_no)
        obsIt.uucForCalibration = srfItN.instrument
        obsIt.save()

        prObsIt = Pressure.objects.create(observation=obsIt, calibratedBy=request.user, remarks=remarks)

        for item in allvalue:

            instr = pressureItem.objects.create(instrument=UUCMaster.objects.get(id=srfItN.instrument.id))

            instr.job_no = item['sn']

            if item.get('uuc'):
                instr.nominal_value = item['uuc']

            if item.get('x1'):
                instr.observation1 = item['x1']
            if item.get('x2'):
                instr.observation2 = item['x2']
            if item.get('x3'):
                instr.observation3 = item['x3']
            if item.get('x4'):
                instr.observation4 = item['x4']
            if item.get('x5'):
                instr.observation5 = item['x5']
            if item.get('x6'):
                instr.observation6 = item['x6']

            instr.save()
            prObsIt.pressure_item.add(instr)
            prObsIt.save()

        prObsIt.save()

        print(instr, "aebwqsdkajnfbjadbfbjs")
        print(prObsIt, "aebwqhb efwhbafhjbsfa fsajbfhjdf bfhbjs")

        id = instr.pk

        # image1 = os.path.join(BASE_DIR, 'static') + 'img/quotation/main_logo.png'
        # html_string = render_to_string('testmul.html', { })

        return redirect('observation:presureuncertaintest', id)


def presureuncertaintest(request, id):
    pres_inst = pressureItem.objects.get(id=id)

    print(pres_inst, "ahsadfhsadbfjsdh")


@csrf_exempt
def PrUncertainView(request):
    if request.method == "POST":
        duc_id = request.POST.get('duc_id')
        cal_point = request.POST.get('cal_point')
        obs1 = request.POST.get('obs1')
        obs2 = request.POST.get('obs2')
        obs3 = request.POST.get('obs3')
        obs4 = request.POST.get('obs4')
        obs5 = request.POST.get('obs5')
        obs6 = request.POST.get('obs6')
        print("OOOOOOOOOOOOOOOOOOOOOOOO")

        abc = None
        if obs1 != '':
            abc = pr_ItemUncertainty(duc_id, obs1, obs2, obs3, obs4, obs5, obs6, cal_point)

    print(json.dumps(abc))
    return HttpResponse(json.dumps(abc))

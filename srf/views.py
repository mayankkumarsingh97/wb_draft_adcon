# Create your views here.
from django.shortcuts import render, redirect
# import os.path
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from django.contrib.auth.decorators import login_required
import json
import datetime, time
from datetime import date
from datetime import datetime
from django.utils.dateformat import DateFormat
from django.db.models import F
from django.db.models import Q
from django.utils import timezone
from contacts.models import Contact


from .models import ServiceRequirement, SRFItem, STATUS_CHOICE, Signature
from srf.forms import SRFForm, srfItemForm, Signature
from uuc.models import UUCMaster
from accounts.models import Account
from job.models import Jobs
from workorder.models import workingorder
from teams.models import Teams
from user.models import User
from instrument.models import InstrumentalDetail
from common.decorators import division_based_access_for_technical

monthN = timezone.now().month
yearN = timezone.now().year
todayN = timezone.now().day
dayN = timezone.now().day
getsuga = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sept', 'Oct', 'Nov', 'Dec']


@login_required
@division_based_access_for_technical
def srfdashboard(request):
    if request.user.is_admin == True:
       srf = ServiceRequirement.objects.filter(Q(status="Pending") | Q(status="New") | Q(status="Assigned")).order_by("-id")
    else:
        srf=ServiceRequirement.objects.filter(Q(status="Pending") | Q(status="New") | Q(status="Assigned",created_by=request.user)).order_by("-id")

    jobbacklog = Jobs.objects.filter(srf__isnull=True,created_on__month=monthN)


    cJobBack = 0
    cJobPr = 0
    pJobBack = 0
    pJobPr = 0
    mJobBack = 0
    mJobPr = 0

    for item in jobbacklog:
        for items in item.wo_job.all():

            for itemd in items.wo_item.all():
                if itemd.qty:
                    cJobBack += int(itemd.qty)
                    cJobPr += (int(itemd.qty)*(int(itemd.unit_price)))
                else:
                    pass
    jobbacklogC = jobbacklog.count()

    # passingJob = Jobs.objects.filter(srf__isnull=False, certificate__isnull=True, invoice__isnull=True,created_on__month=monthN)
    passingJob = Jobs.objects.filter(srf__isnull=False, created_on__month=monthN)

    for item in passingJob:
        for items in item.wo_job.all():
            for itemd in items.wo_item.all():
                pJobBack += int(itemd.qty)
                pJobPr += (int(itemd.qty)*(int(itemd.unit_price)))


    # passingJobC = Jobs.objects.filter(srf__isnull=False, certificate__isnull=True, invoice__isnull=True,created_on__month=monthN).count()
    passingJobC = Jobs.objects.filter(srf__isnull=False, invoice__isnull=True,created_on__month=monthN).count()

    # jobcomplete = Jobs.objects.filter(srf__isnull=False, certificate__isnull=False, invoice__isnull=False, created_on__month=monthN)
    jobcomplete = Jobs.objects.filter(srf__isnull=False, invoice__isnull=False, created_on__month=monthN)
    jobcompleteC = jobcomplete.count()
    srfT = ServiceRequirement.objects.all()
    srfTC = srfT.count()
    for item in jobcomplete:
        for items in item.wo_job.all():
            for itemd in items.wo_item.all():
                pJobBack += int(itemd.qty)
                pJobPr += (int(itemd.qty)*(int(itemd.unit_price)))
    workorder = workingorder.objects.all()

    if request.user.is_admin == True:
       pending_workorder = workingorder.objects.filter(is_srf=False)
    else:
        pending_workorder =workingorder.objects.filter(is_srf=False,created_by=request.user)
    # working = workingorder.objects.filter(Q(status="Pending") | Q(status="New"))
    context={
    # "working":working,
    'srf':srf,
    'jobbacklog': jobbacklog,
    'jobbacklogC': jobbacklogC,
    'passingJobC':passingJobC,
    'cJobBack': cJobBack,
    'cJobPr': cJobPr,
    'pJobBack': pJobBack,
    'pJobPr': pJobPr,
    'mJobBack': mJobBack,
    'mJobPr': mJobPr,
    'jobcompleteC': jobcompleteC,
    'srfTC': srfTC,

    'workorder': workorder,
    'pending_workorder':pending_workorder


    }
    return render(request,"srfdashboard.html",context)




import random
import string
@division_based_access_for_technical
@login_required
def newSRF(request):
    data = {'srfno': '1234567'}
    form = SRFForm(initial=data)
    form1 = srfItemForm()
    ints = UUCMaster.objects.all()

    # print('Signature',sig)
    if request.method=="POST":
        srfno= request.POST.get('srfno')
        print("check srfno", srfno)
        applied_date=request.POST.get('applied_date')
        customer_ref = request.POST.get('customer_ref')
        customer=request.POST.get('customer')
        contact=request.POST.get('contact')
        contact_name=request.POST.get('contact_name')
        print("check contact", contact_name)
        # accountN = Account.objects.get(id=int(customer))
        accountN = Account.objects.get(id=customer)
        decision_rule=request.POST.get('decision_rule')
        validity_of_calibration=request.POST.get('validity_of_calibration')
        special_instructions=request.POST.get('special_instructions')
        expected_date=request.POST.get('expected_date')
        starting_date = request.POST.get('starting_date')
        end_date = request.POST.get('end_date')
        billNo= request.POST.get('billNo')
        bill_date=request.POST.get('bill_date')
        preparedBy=request.POST.get('preparedBy')
        signature=request.POST.get('signature')
        print('check prep..', signature)
        checkedBy=request.POST.get('checkedBy')
        allvalue = request.POST.getlist('arrayOID[]')
        allvalue = json.loads(allvalue[0])


        srfObj = ServiceRequirement.objects.create(srfno=srfno)
        srfObj.status = "New"

        srfObj.applied_date=applied_date
        srfObj.customer=accountN
        srfObj.contact_name=Account.objects.get(id=customer).contact_name
        # srfObj.contact = Contact.objects.get(id=contact)

        srfObj.customer_ref=customer_ref
        # if cust_date =="":
        # srfObj.cust_date=datetime.date.today()
        # else:dataP = ServiceRequirement.objects.get(id=id)
        form = SRFForm(instance=srfObj)

        form1 = srfItemForm()
        ints = UUCMaster.objects.all()
        #     srfObj.cust_date=expected_date
        # srfObj.cust_date=cust_date
        srfObj.signature=Signature.objects.get(id=signature)
        srfObj.decision_rule=decision_rule
        srfObj.validity_of_calibration=validity_of_calibration
        srfObj.special_instructions=special_instructions
        srfObj.expected_date=expected_date
        srfObj.created_by=request.user

        # srfObj.starting_date=starting_date
        # srfObj.end_date=end_date
        # srfObj.billNo=billNo
        # srfObj.bill_date=bill_date

        # srfObj.preparedBy=Teams.objects.get(id=preparedBy)
        # srfObj.checkedBy=Teams.objects.get(id=checkedBy)
        for item in allvalue:

            fullNo = int(item['itemName'])
            instr = SRFItem.objects.create(instrument=UUCMaster.objects.get(id=fullNo))

            instr.job_no = item['sNo']
            if item.get('mfrno'):
                instr.mfrno = item['mfrno']
            if item.get('make_model'):
                instr.make_model = item['make_model']
            if item.get('range'):
                instr.range = item['range']
            if item.get('least_count'):
                instr.least_count = item['least_count']
            if item.get('accuracy'):
                instr.accuracy = item['accuracy']
            if item.get('partyID'):
                instr.partyID = item['partyID']
            # if item.get('charges'):
            #     instr.charges = item['charges']
            if item.get('accessories'):
                instr.accessories = item['accessories']
            instr.save()
            srfObj.instrument.add(instr)
            srfObj.save()

        srfObj.save()

    context={
        'form':form,
        'form1': form1,
        'ints': ints,
    }
    return render(request,"newSRF.html",context)


@division_based_access_for_technical
@login_required
def updateSRF(request,id):

    dataP = ServiceRequirement.objects.get(id=id)
    print("signature",dataP.signature)
    form = SRFForm(instance=dataP)

    form1 = srfItemForm()
    ints = UUCMaster.objects.all()
    print(ints)
    if request.method=="POST":
        srfno= request.POST.get('srfno')
        status= request.POST.get('status')
        print("status", status)
        priority= request.POST.get('priorities')
        print("priority", priority)
        applied_date=request.POST.get('applied_date')
        customer=request.POST.get('customer')
        customer_ref = request.POST.get('customer_ref')
        contact = request.POST.get('contact')
        contact_name = request.POST.get('contact_name')
        signature=request.POST.get('signature')
        print("check contact", contact_name)
        accountN = Account.objects.get(id=int(customer))
        decision_rule=request.POST.get('decision_rule')
        validity_of_calibration=request.POST.get('validity_of_calibration')
        special_instructions=request.POST.get('special_instructions')
        expected_date=request.POST.get('expected_date')
        starting_date = request.POST.get('starting_date')
        end_date = request.POST.get('end_date')
        billNo= request.POST.get('billNo')
        bill_date=request.POST.get('bill_date')
        preparedBy=request.POST.get('preparedBy')
        checkedBy=request.POST.get('checkedBy')
        allvalue = request.POST.getlist('arrayOID[]')
        allvalue = json.loads(allvalue[0])

        print("check instrument data",allvalue)

        #jaldkjdaslkjdlajasdlsdjaldas
        # accountN = Account.objects.get(id=int(jhkjh))

        # srfObj = ServiceRequirement.objects.create(srfno=srfno)
        srfObj = dataP
        print(srfObj)
        srfObj.srfno = srfno
        srfObj.status = status
        srfObj.priorities = priority
        srfObj.applied_date=applied_date
        srfObj.customer=accountN
        srfObj.contact_name=contact_name
        srfObj.signature=Signature.objects.get(id=signature)
        # srfObj.contact = Contact.objects.get(id=contact)


        srfObj.customer_ref=customer_ref


        srfObj.decision_rule=decision_rule
        srfObj.validity_of_calibration=validity_of_calibration
        srfObj.special_instructions=special_instructions
        srfObj.expected_date=expected_date


        # srfObj.starting_date=starting_date
        # srfObj.end_date=end_date
        # srfObj.billNo=billNo
        # srfObj.bill_date=bill_date

        # srfObj.preparedBy= Teams.objects.get(id=preparedBy)
        # srfObj.checkedBy= Teams.objects.get(id=checkedBy)
        srfObj.instrument.all().delete()
        print("check all value....", allvalue)

        for item in allvalue:

            fullNo = int(item.get('itemName'))
            instr = SRFItem.objects.create(instrument=UUCMaster.objects.get(id=fullNo))

            instr.job_no = item.get('sNo')
            if item.get('mfrno'):
                instr.mfrno = item.get('mfrno')
            if item.get('make_model'):
                instr.make_model = item.get('make_model')
            if item.get('accuracy'):
                instr.accuracy = item.get('accuracy')
            if item.get('range'):
                instr.range = item['range']
            if item.get('least_count'):
                instr.least_count = item['least_count']
            if item.get('partyID'):
                instr.partyID = item.get('partyID')
            # if item.get('charges'):
            #     instr.charges = item.get('charges')
            if item.get('accessories'):
                instr.accessories = item.get('accessories')
            instr.save()
            srfObj.instrument.add(instr)
            srfObj.save()

        srfObj.save()


    context={
        'form':form,
        'form1': form1,
        'ints': ints,
        'dataP': dataP
    }
    return render(request,"updateSRF.html",context)


@division_based_access_for_technical
@login_required
def viewSRF(request,id):
    team = Teams.objects.all()
    user = User.objects.all()
    print(id)
    instrument = InstrumentalDetail.objects.all()
    srf = ServiceRequirement.objects.get(id=id)
    # form = SRFForm()
    dataP = ServiceRequirement.objects.get(id=id)
    form = SRFForm(instance=dataP)

    form1 = srfItemForm()
    ints = UUCMaster.objects.all()


    context={
        'form':form,
        'team' : team,
        'user' : user,
        'instrument' : instrument,
        'srf' : srf,
        'form1': form1,
        'ints': ints,
        'dataP': dataP
    }
    return render(request,"viewSRF.html",context)

@division_based_access_for_technical
@login_required
def deleteSRF(request,id):
    SRF = ServiceRequirement.objects.get(id=id)
    SRF.delete()
    return HttpResponseRedirect(request.META.get('HTTP_REFERER'))


@login_required
def sendsrf(request,id):
    quo = ServiceRequirement.objects.get(id=id)


    context={
    'quo':quo,

    }
    return render(request,"srf.html",context)


@login_required
def sendsrf1(request,id):
    quo = ServiceRequirement.objects.get(id=id)


    context={
    'quo':quo,

    }
    return render(request,"srf1.html",context)

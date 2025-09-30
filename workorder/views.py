from django.shortcuts import render
from django.shortcuts import render, redirect
# import os.path
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from django.contrib.auth.decorators import login_required
import json
import datetime, time
from datetime import date
from django.utils.dateformat import DateFormat
from django.db.models import F
from django.db.models import Q
from django.utils import timezone
from datetime import datetime

# Create your views here.

from django.contrib.auth.decorators import login_required


from .models import workingorder, woItem
from .forms import workingorderForm, woItemForm
from uuc.models import UUCMaster
from accounts.models import Account
from job.models import Jobs
from contacts.models import Contact
from user.models import User
from quotation.models import Quotation
from common.utils import STATUS_CHOICE, PRIORITY_CHOICE
from teams.models import Teams
from instrument.models import instrumentMaster
from srf.forms import SRFForm,STATUS_CHOICE, srfItemForm
from srf.models import ServiceRequirement, SRFItem, STATUS_CHOICE
from common.decorators import division_based_access_for_technical


@division_based_access_for_technical
@login_required
def workingorderdashboard(request):
    if request.user.is_admin == True:
       working = workingorder.objects.filter(account__isnull=False).order_by('-id')
    else:
        working =workingorder.objects.filter(account__isnull=False,created_by=request.user).order_by('-id')
    if request.user.is_admin == True:
       workingP = working.filter(is_srf=False)
    else:
        workingP = working.filter(is_srf=False,created_by=request.user)
    # print(request.user.username)
    context ={
    "working":working,
    'workingP': workingP
    }
    return render(request,"workorder-dashboard.html",context)

@division_based_access_for_technical
@login_required
def addworkorder(request):
    # eniquiry = Enquiry.objects.get(id=id)
    # jobs = JobItems.objects.all()
    form = workingorderForm()
    form1 = woItemForm()
    ints = UUCMaster.objects.all()
    if request.method == "POST":
        # company_name = request.POST.get('company_name')
        working_status = request.POST.get('working_status')
        priorities = request.POST.get('priorities')
        contact = request.POST.get('contact')
        account = request.POST.get('account')
        assigned_to = request.POST.get('assigned_to')
        assigned_on = request.POST.get('assigned_on')
        print("check asigned to...." ,assigned_on)
        quotation = request.POST.get('quotation')
        # instrument = request.POST.getlist('instrument')
        # work_file = request.FILES.get('work_file')
        allvalue = request.POST.getlist('arrayOID[]')
        allvalue = json.loads(allvalue[0])
        accountN = Account.objects.get(id=int(account))
        working = workingorder.objects.create(account=accountN)
        working.working_status = working_status
        working.priorities=priorities
        working.created_by=request.user
        # working.created_by= User.objects.get(id=request.user.id)
        working.assigned_on=assigned_on
        working.contact_name= Account.objects.get(id=account).contact_name

        working.job = Jobs.objects.create(client=accountN)
        # working.contact = Contact.objects.get(id= int(contact))
        try:
            working.account = Account.objects.get(id= account)
        except:
            pass
        okT = User.objects.get(id= assigned_to)
        working.assigned_to.add(okT)
        working.quotation = Quotation.objects.get(id= quotation)

        for item in  allvalue:
                instr = woItem.objects.create(itemName=UUCMaster.objects.get(id=item['itemName']))
                instr.qty = item['qty']
                instr.unit_price = item['unit_price']
                instr.save()
                working.wo_item.add(instr)
                working.save()

        working.save()




    context={
        'form':form,
        'form1':form1,
        'ints': ints
        # 'jobs':jobs,
    }
    return render(request,"add-workorder.html",context)

@division_based_access_for_technical
@login_required
def viewworkorder(request,id):
    working = workingorder.objects.get(id=id)
    form = workingorderForm(instance=working)
    print('contact name test', working.contact_name)
    form1 = woItemForm()
    assigned=User.objects.all()
    print(id)

    context={
        'form':form,
        'form1': form1,
        'working': working,
        'assigned':assigned
    }
    return render(request,"view-workorder.html",context)

@division_based_access_for_technical
@login_required
def updateworkorder(request,id):
    status = STATUS_CHOICE
    priority = PRIORITY_CHOICE
    contact = Contact.objects.all()
    account = Account.objects.all()
    assigned_to = User.objects.all()
    quotation = Quotation.objects.all()
    instrument = instrumentMaster.objects.all()
    working = workingorder.objects.get(id=id)
    # print(working.instrument.all())
    # jobs = JobItems.objects.all()
    work_id = []
    ints = UUCMaster.objects.all()
    for item in working.wo_item.all():
        work_id.append(item.itemName.id)
    # ids    = work_id.values_list('pk', flat=True)
    # woItem.objects.values('id').
    print("1st check", working.assigned_to)
    form = workingorderForm(instance=working)
    form1 = woItemForm()
    if request.method == "POST":

        # company_name = request.POST.get('company_name')
        working_status = request.POST.get('working_status')
        contact_name = request.POST.get('contact_name')
        priorities = request.POST.get('priorities')
        # contact = request.POST.get('contact')
        contact_name = request.POST.get('contact_name')
        account = request.POST.get('account')
        assigned_to = request.POST.get('assigned_to')
        assigned_on = request.POST.get('assigned_on')
        print(f'assignedto check data {assigned_on}')
        quotation = request.POST.get('quotation')
        allvalue = request.POST.getlist('arrayOID[]')


        allvalue = json.loads(allvalue[0])
        # print(instruments)
        # works = workingorder.objects.get(id=id)
        # working.company_name=company_name
        working.working_status = working_status

        working.priorities=priorities
        working.assigned_on=assigned_on
        working.quotation= Quotation.objects.get(id=quotation)
        # working.contact = Contact.objects.get(id= contact)
        working.account = Account.objects.get(id=account)
        working.contact_name =Account.objects.get(id=account).contact_name
        working.save()
        try:
            working.account = Account.objects.get(id= account)
        except:
            pass
            # raise
        # working.assigned_to.clear()
        working.assigned_to.clear()
        # for item in assigned_to:
        #     lead.assigned_to.add(User.objects.get(id=item))
        #     lead.save()
        if assigned_to:
            abcd = User.objects.get(id= assigned_to)
            print(abcd)
            working.assigned_to.add(abcd)
            working.save()
            print(f'check insert data {working.assigned_to}')
        print(f'check assigned to data {assigned_to}')
        # working.quotation = Quotation.objects.get(id= quotation)
        print(allvalue)
        working.save()
        print("--------")
        working.wo_item.all().delete()
        for item in  allvalue:
                instr = woItem.objects.create(itemName=UUCMaster.objects.get(id=item['itemName']))
                instr.qty = item['qty']
                instr.unit_price = item['unit_price']
                print(instr)
                instr.save()
                working.wo_item.add(instr)
                working.save()

        working.save()

    print(working.assigned_to.all())
    context={
        'form':form,
        'form1': form1,
        'status':status,
        'priority':priority,
        'contact':contact,
        'account':account,
        'assigned_to':assigned_to,
        'quotation':quotation,
        'instrument':instrument,
        'working':working,
        'work_id': work_id,
        'ints': ints
    }
    return render(request,"update-workorder.html",context)


@division_based_access_for_technical
@login_required
def deleteworkorder(request,id):
    working = workingorder.objects.get(id=id)
    working.delete()
    return HttpResponseRedirect(request.META.get('HTTP_REFERER'))


@division_based_access_for_technical
@login_required
def pushtosrf(request,id):

    working = workingorder.objects.get(id=id)
    woform = workingorderForm(instance=working)
    if working.is_srf==True:
        return redirect('dashboard:dashboard')
    data = {'srfno': '1234567','applied_date':datetime.today(),'location': working.location, 'job': working.job, 'priorities': working.priorities, 'contact': working.contact, 'customer':working.account }
    form = SRFForm(data=data)
    form1 = srfItemForm()
    working.working_status = "Pending"
    abc = working.wo_item.all()

    emptyArray = []
    for item in abc:
        emptyDict = {}
        for items in range(int(item.qty)):
            emptyDict['itemName']=item.itemName
            emptyDict['id'] = item.itemName.id
            emptyArray.append(emptyDict)
    working.save()
    if request.method=="POST":
        srfno= request.POST.get('srfno')
        print(srfno)
        applied_date=request.POST.get('applied_date')
        customer_ref = request.POST.get('customer_ref')
        customer=request.POST.get('customer')
        contact = request.POST.get('contact')
        contact_name = request.POST.get('contact_name')
        print("check cont", contact)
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




        srfObj = ServiceRequirement.objects.create(srfno=srfno)

        srfObj.customer=accountN
        srfObj.status = "New"

        srfObj.applied_date = applied_date
        srfObj.contact_name = contact_name
        # srfObj.contact = Contact.objects.get(id=contact)


        srfObj.customer_ref=customer_ref
        # if cust_date =="":
        # srfObj.cust_date=datetime.today()
        # else:
        #     srfObj.cust_date=expected_date
        # srfObj.cust_date=cust_date

        srfObj.decision_rule=decision_rule
        srfObj.validity_of_calibration=validity_of_calibration
        srfObj.special_instructions=special_instructions
        srfObj.expected_date=expected_date
        #
        # srfObj.starting_date=starting_date
        # srfObj.end_date=end_date
        # srfObj.billNo=billNo
        # srfObj.bill_date=bill_date
        # srfObj.preparedBy=Teams.objects.get(id=preparedBy)
        # srfObj.checkedBy=Teams.objects.get(id=checkedBy)
        # working.job.srf = srfObj
        # # print(srfObj)

        # print(allvalue)
        for item in allvalue:
            print(item)

            fullNo = int(item['itemName'])
            instr = SRFItem.objects.create(instrument=UUCMaster.objects.get(id=fullNo))

            instr.job_no = item['sNo']
            if item.get('mfrno'):
                instr.mfrno = item['mfrno']
            if item.get('make_model'):
                instr.make_model = item['make_model']
            if item.get('accuracy'):
                instr.accuracy = item['accuracy']
            if item.get('partyID'):
                instr.partyID = item['partyID']
            # if item.get('charges'):
            #     instr.charges = item['charges']
            if item.get('range'):
                instr.range = item['range']
            if item.get('least_count'):
                instr.least_count = item['least_count']
            if item.get('accessories'):
                instr.accessories = item['accessories']
            instr.save()
            srfObj.instrument.add(instr)
            srfObj.save()


        srfObj.save()
        working.is_srf = True
        working.save()
        # srf.save()
        return redirect('srf:srfdashboard')

    context = {
    'form': form,
    'form1': form1,
    'working': working,
    'emptyArray': emptyArray,
    'woform':woform
    }
    return render(request,"pushtosrf.html",context)

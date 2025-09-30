
import datetime
import os.path
import json
from django.shortcuts import render,redirect
from home.models import *
from opportunity.models import *
from accounts.models import *
from .models import *

from django.contrib.auth.models import User, Group
from django.contrib.auth import authenticate, user_logged_in
from django.contrib.auth.decorators import login_required
import datetime, time
from datetime import date
from django.utils.dateformat import DateFormat
from django.utils.formats import get_format
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from django.contrib import messages
from django.core.mail import send_mail
from .forms import *
from accounts.models import Tags,Account
from common.utils import *
from django.db.models import F
from django.db.models import Q
from leads.models import *
from opportunity.models import *
from opportunity.views import *
# If modifying these scopes, delete the file token.json
import datetime
from django.contrib.auth import get_user_model
from common.models import User,Address
from uuc.models import UUCMaster
ACCOUNT_STATUS_CHOICE = (("open", "Open"), ("close", "Close"))
from django.utils import timezone
# User = get_user_model()
from django.db.models import Func
from django.db.models import Sum
from opportunity.forms import *
getsuga = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sept', 'Oct', 'Nov', 'Dec']

import django.utils.timezone as timezone

monthN = timezone.now().month
yearN = timezone.now().year
todayN = timezone.now().day
dayN = timezone.now().day


class Month(Func):
    function = 'EXTRACT'
    template = '%(function)s(MONTH from %(expressions)s)'
    output_field = models.IntegerField()

# Create your views here.
from django.contrib.auth.decorators import login_required

from .models import instrumentMaster, equipmentLogbook, calibrationRecord, maintenanceRecord

@login_required
def instrumentdashboard(request):
    current_month = datetime.now().month
    ichigo = []
    kurosaki = []
    print(type(current_month))
    for item in range(1,current_month+1):
        gop = Lead.objects.filter(created_on__month=item).count()
        ichigo.append(gop)
        kurosaki.append(getsuga[item-1])
    choices = [20 ,40 ,40 , 80, 60, 50, 100]

    satish = []
    atul = []
    for item in range(1,current_month+1):
        aop =  Opportunity.objects.filter(created_on__month=item).count()
        satish.append(aop)
        atul.append(getsuga[item-1])
    choices = [20 ,40 ,40 , 80, 60, 50, 100]

    rahul = []
    priyanka = []
    for item in range(1,current_month+1):
        acc =  Account.objects.filter(created_on__month=item).count()
        rahul.append(acc)
        priyanka.append(getsuga[item-1])
    choices = [20 ,40 ,40 , 80, 60, 50, 100]
    # print(rahul)

    if request.method == 'POST':
         emp = request.user
         leaveType = request.POST.get('leave_Type')
         title = request.POST.get('title')
         description = request.POST.get('description')
         from_date = request.POST.get('from_date')
         to_date = request.POST.get('to_date')
         print("title==",title,"==leaveType==",leaveType,"==description==",description,"==from_date==",from_date,"==to_date==",to_date)
         leaveapp = Leave.objects.create(employee=emp,leave_Type=leaveType)
         leaveapp.title = title
         leaveapp.description = description
         leaveapp.from_date = from_date
         leaveapp.to_date = to_date
         leaveapp.save()


    all_instruments = instrumentMaster.objects.all()
    iNeed = monthN+1
    next_month = instrumentMaster.objects.filter(calibration_date__month=iNeed)
    this_month = instrumentMaster.objects.filter(calibration_date__month=monthN)
    accounts = instrumentMaster.objects.all()
    activeLead = Lead.objects.filter(is_active=True).count()
    activeOpp = Opportunity.objects.filter(is_active=True).count()
    activeCustomer = Opportunity.objects.filter(is_active=True).count()

    context ={
    'ichigo': ichigo,
    'kurosaki': kurosaki,
    'satish': satish,
    'atul': atul,
    'priyanka': priyanka,
    'rahul': rahul,
    'leads': leads,
    'opp':opp,
    'accounts':accounts,
    'activeLead':activeLead,
    'activeOpp': activeOpp,
    'activeCustomer':activeCustomer,
    'next_month': next_month,
    'this_month': this_month

    }
    return render(request, "instrumentdashboard.html", context)


@login_required
def add_new_instrumentmaster(request):
    print("API called")
    form = instrumentMasterForm()
    if request.method == "POST":
        type = request.POST.get('type')
        units = request.POST.get('units')
        clarification = request.POST.get('clarification')
        instrument_name = request.POST.get('instrument_name')
        size = request.POST.get('size')
        lc_resolution = request.POST.get('lc_resolution')
        make = request.POST.get('make')
        serial_no = request.POST.get('serial_no')
        id_mark = request.POST.get('id_mark')
        calibrated_by = request.POST.get('calibrated_by')
        cert_no = request.POST.get('cert_no')
        calibration_date = request.POST.get('calibration_date')
        calibration_due_date = request.POST.get('calibration_due_date')
        # allvalue = request.POST.getlist('arrayOID[]')
        # print("uuc details1..:",allvalue)
        # allvalueN = request.POST.getlist('arrayOIN[]')
        # print("uuc detailsssss....", allvalueN)

        new_instr = instrumentMaster.objects.create(instrument_name=instrument_name)
        new_instr.type = type
        new_instr.units = units
        new_instr.clarification = clarification
        # new_instr.image = items['image']
        new_instr.size = size
        new_instr.lc_resolution = lc_resolution
        new_instr.make = make
        new_instr.serial_no = serial_no
        new_instr.id_mark = id_mark
        new_instr.calibrated_by = calibrated_by
        new_instr.cert_no = cert_no
        new_instr.calibration_date = calibration_date
        new_instr.calibration_due_date = calibration_due_date
        new_instr.save()
        return redirect('instrument:instrumentdashboard')

        # for items in allvalueN:
        #      new_instr = UUCMaster.objects.create(instrument_name=items['itemName'])
        #      new_instr.size = items['size']
        #      new_instr.parameter = items['parameter']
        #      new_instr.lc_resolution = items['lc_resolution']
        #      new_instr.image = items['image']
        #      new_instr.material_type = items['material_type']
        #      new_instr.procedure_master = ProcedureMaster.objects.get(id=items['procedure_master'])
        #      new_instr.save()
    context = {
        'form': form,
    }
    return render(request, "add_new_instrumentmaster.html", context)


@login_required
def update_instrumentmaster(request, id):
    instru = instrumentMaster.objects.get(id=id)
    print("API called")
    form = instrumentMasterForm(instance=instru)
    if request.method == "POST":
        type = request.POST.get('type')
        units = request.POST.get('units')
        clarification = request.POST.get('clarification')
        instrument_name = request.POST.get('instrument_name')
        size = request.POST.get('size')
        lc_resolution = request.POST.get('lc_resolution')
        make = request.POST.get('make')
        serial_no = request.POST.get('serial_no')
        id_mark = request.POST.get('id_mark')
        calibrated_by = request.POST.get('calibrated_by')
        cert_no = request.POST.get('cert_no')
        calibration_date = request.POST.get('calibration_date')
        calibration_due_date = request.POST.get('calibration_due_date')
        checked_in_date = request.POST.get('checked_in_date')
        # allvalue = request.POST.getlist('arrayOID[]')
        # print("uuc details1..:",allvalue)
        # allvalueN = request.POST.getlist('arrayOIN[]')
        # print("uuc detailsssss....", allvalueN)

        # new_instr = instrumentMaster.objects.create(instrument_name=instrument_name)
        new_instr = instrumentMaster.objects.get(id=id)
        new_instr.instrument_name = instrument_name
        new_instr.type = type
        new_instr.units = units
        new_instr.clarification = clarification
        # new_instr.image = items['image']
        new_instr.size = size
        new_instr.lc_resolution = lc_resolution
        new_instr.make = make
        new_instr.serial_no = serial_no
        new_instr.id_mark = id_mark
        new_instr.calibrated_by = calibrated_by
        new_instr.cert_no = cert_no
        new_instr.calibration_date = calibration_date
        new_instr.calibration_due_date = calibration_due_date
        new_instr.checked_in_date = checked_in_date
        new_instr.save()
        return redirect('instrument:instrumentdashboard')

        # for items in allvalueN:
        #      new_instr = UUCMaster.objects.create(instrument_name=items['itemName'])
        #      new_instr.size = items['size']
        #      new_instr.parameter = items['parameter']
        #      new_instr.lc_resolution = items['lc_resolution']
        #      new_instr.image = items['image']
        #      new_instr.material_type = items['material_type']
        #      new_instr.procedure_master = ProcedureMaster.objects.get(id=items['procedure_master'])
        #      new_instr.save()
    context = {
        'form': form,
        'instru':instru
    }
    return render(request, "update_instrumentmaster.html", context)



@login_required
def view_instrument_master(request, id):
    instru = instrumentMaster.objects.get(id=id)
    print("API called")
    form = instrumentMasterForm(instance=instru)

    context = {
        'form': form,
        'instru': instru
    }
    return render(request, "view_instrumentmaster.html", context)

@login_required
def delete_instrument_master(request, id):
    instru = instrumentMaster.objects.get(id=id).delete()
    return HttpResponseRedirect(request.META.get('HTTP_REFERER'))







def instrument_dashboard_test(request):
    # sign = User.objects.filter(is_admin)
    uuc_instr = UUCMaster.objects.all().order_by('-id')
    total_instr = instrumentMaster.objects.all().count()
    calibrated_instr = instrumentMaster.objects.filter(calibration_date__month=datetime.now().month).count()
    checked_instr = instrumentMaster.objects.filter(checked_in_date__month=datetime.now().month).count()
    instr_master = instrumentMaster.objects.all().order_by('-id')
    total_uuc = uuc_instr.count()
    context={
    'uuc_instr':uuc_instr,
    'total_instr':total_instr,
    'calibrated_instr':calibrated_instr,
    'checked_instr':checked_instr,
    'instr_master': instr_master,
    'total_uuc':total_uuc

    }
    return render(request,"instdashboard.html",context)



@login_required
def add_new_equipment_logbook(request):
    form = equipmentLogbookForm()
    form1 = maintenanceRecordForm()
    form2 = calibrationRecordForm()
    users = User.objects.all()
    Acceptance_Criteria = (
        ('Yes', 'Yes'),
        ('No', 'No'),

    )

    if request.method == "POST":
        # equipment_name = request.POST.get('equipment_name')
        # mfrs_sr_no = request.POST.get('mfrs_sr_no')
        # make = request.POST.get('make')
        condition = request.POST.get('condition')
        print("Condiont post data", condition)
        # date_of_purchase = request.POST.get('date_of_purchase')
        date_of_placement_in_service = request.POST.get('date_of_placement_in_service')
        operational_manual = request.POST.get('operational_manual')
        # identification_no = request.POST.get('identification_no')
        # size = request.POST.get('size')
        location = request.POST.get('location')
        name_of_service_agency = request.POST.get('name_of_service_agency')
        contact_person = request.POST.get('contact_person')
        contact_no = request.POST.get('contact_no')
        acceptance_criteria = request.POST.get('acceptance_criteria')
        # calibration_record = request.POST.get('calibration_record')
        # maintenance_record = request.POST.get('maintenance_record')
        instrument_name = request.POST.get('instrument_name')
        print("......>>>", instrument_name)
        # print("tset", equipment_name)
        maintenance_record = request.POST.getlist('arrayOID[]')
        calibration_record = request.POST.getlist('arrayOID2[]')

        maintenance_record = json.loads(maintenance_record[0])
        calibration_record = json.loads(calibration_record[0])

        print(">>>>>>>>>", maintenance_record)
        print("calibration >>>>>>>>>", calibration_record)

        eqp_lgbook = equipmentLogbook.objects.create(condition=condition)
        # eqp_lgbook.date_of_purchase = date_of_purchase
        # eqp_lgbook.mfrs_sr_no = mfrs_sr_no
        eqp_lgbook.date_of_placement_in_service = date_of_placement_in_service
        eqp_lgbook.instrument_name = instrumentMaster.objects.get(id=instrument_name)
        # eqp_lgbook.make = make
        # eqp_lgbook.condition = condition
        eqp_lgbook.operational_manual = operational_manual
        # eqp_lgbook.identification_no = identification_no
        # eqp_lgbook.size = size
        eqp_lgbook.location = location
        eqp_lgbook.name_of_service_agency = name_of_service_agency
        eqp_lgbook.contact_person = contact_person
        eqp_lgbook.contact_no = contact_no
        eqp_lgbook.acceptance_criteria = acceptance_criteria
        ####

        for item in maintenance_record:
                mnt_record = maintenanceRecord.objects.create(date=item['date'])
                mnt_record.details_of_work_done = item['details_of_work_done']
                mnt_record.valid_upto = item['valid_upto']
                # mnt_record.sign = item['sign']
                mnt_record.save()
                eqp_lgbook.maintenance_record.add(mnt_record)
                # eqp_lgbook.save()

        for item in calibration_record:
                cal_record = calibrationRecord.objects.create(date_of_calibration=item['date_of_calibration'])
                cal_record.calibration_certificate_no = item['calibration_certificate_no']
                cal_record.calibration_valid_upto = item['calibration_valid_upto']
                cal_record.acceptance_criteria_matched = item['acceptance_criteria_matched']
                cal_record.date_in_place_at_service = item['date_in_place_at_service']
                cal_record.calibrated_by = User.objects.get(id=item['calibrated_by'])
                cal_record.approved_by = User.objects.get(id=item['approved_by'])
                # mnt_record.sign = item['sign']
                cal_record.save()
                eqp_lgbook.calibration_record.add(cal_record)
                # eqp_lgbook.save()
        eqp_lgbook.save()


    context = {
        'form': form,
        'form1': form1,
        'form2': form2,
        'users': users,
        'Acceptance_Criteria': Acceptance_Criteria

    }
    return render(request, "create_equipment_logbook.html", context)


@login_required
def view_equipment_logbook(request, id):
    eqp_logbook = equipmentLogbook.objects.get(id=id)
    form = equipmentLogbookForm(instance=eqp_logbook)

    form1 = []
    # test by, shiva
    for item in eqp_logbook.maintenance_record.all():
        axy = maintenanceRecordForm(instance=item)
        form1.append(axy)
    print(form1)

    form2 = []
    for item2 in eqp_logbook.calibration_record.all():
        print("Inside loops", item2)
        cal_recd = calibrationRecordForm(instance=item2)
        form2.append(cal_recd)
    print("test all", form2)
    users = User.objects.all()
    Acceptance_Criteria = (
        ('Yes', 'Yes'),
        ('No', 'No'),

    )


    context = {
        'form': form,
        'form1': form1,
        'form2': form2,
        'users': users,
        'Acceptance_Criteria': Acceptance_Criteria

    }
    return render(request, "view_equipment_logbook.html", context)

@login_required
def delete_equipment_logbook(request, id):
    instru = equipmentLogbook.objects.get(id=id).delete()
    return HttpResponseRedirect(request.META.get('HTTP_REFERER'))


@login_required
def add_new_internal_auditplan(request):
    form = internalAuditPlanForm
    users = User.objects.all()
    form1 = internalAuditPlanItemsForm()
    if request.method == "POST":
        audit_no = request.POST.get('audit_no')
        year = request.POST.get('year')
        quality_manager = request.POST.get('quality_manager')
        prepared_by = request.POST.get('prepared_by')
        allvalue = request.POST.getlist('arrayOID[]')
        allvalue = json.loads(allvalue[0])

        print(">>>>>>>>>", allvalue)
        internanal_audtPlan = InternalAuditPlan.objects.create(audit_no=audit_no, year=year)
        internanal_audtPlan.quality_manager = User.objects.get(id=quality_manager)
        internanal_audtPlan.prepared_by = User.objects.get(id=prepared_by)

        for item in allvalue:
            audit_item = InternalAuditPlanItem.objects.create(month=item['month'])
            audit_item.plan_date_of_audit = item['plan_date_of_audit']
            audit_item.actual_date_of_audit = item['actual_date_of_audit']
            audit_item.save()
            internanal_audtPlan.audit_item.add(audit_item)
        internanal_audtPlan.save()




    context = {
        'form': form,
        'form1': form1
    }
    return render(request, "create_internalauditplan.html", context)

@login_required
def view_internal_auditplan(request, id):
    audit_plan = InternalAuditPlan.objects.get(id=id)
    form = internalAuditPlanForm(instance=audit_plan)

    form1 = []
    # test by, shiva
    for item in audit_plan.audit_item.all():
        axy = internalAuditPlanItemsForm(instance=item)
        form1.append(axy)
    print(form1)
    users = User.objects.all()

    context = {
        'form': form,
        'form1': form1,
        'users': users,

    }
    return render(request, "view_internalauditplan.html", context)


@login_required
def delete_internal_auditplan(request, id):
    instru = InternalAuditPlan.objects.get(id=id).delete()
    return HttpResponseRedirect(request.META.get('HTTP_REFERER'))


@login_required
def update_internal_auditplan(request, id):
    audit_plan = InternalAuditPlan.objects.get(id=id)
    form = internalAuditPlanForm(instance=audit_plan)
    form1 = internalAuditPlanItemsForm()

    form2 = []
    # test by, shiva
    for item in audit_plan.audit_item.all():
        axy = internalAuditPlanItemsForm(instance=item)
        form2.append(axy)
    print(form2)
    users = User.objects.all()
    if request.method == "POST":
        audit_no = request.POST.get('audit_no')
        year = request.POST.get('year')
        quality_manager = request.POST.get('quality_manager')
        prepared_by = request.POST.get('prepared_by')
        allvalue = request.POST.getlist('arrayOID[]')
        allvalue = json.loads(allvalue[0])

        print(">>>>>>>>>", allvalue)
        internanal_audtPlan = InternalAuditPlan.objects.get(id=id)
        # internanal_audtPlan = InternalAuditPlan.objects.create(audit_no=audit_no, year=year)
        internanal_audtPlan.audit_no = audit_no
        internanal_audtPlan.year = year
        internanal_audtPlan.quality_manager = User.objects.get(id=quality_manager)
        internanal_audtPlan.prepared_by = User.objects.get(id=prepared_by)
        # internanal_audtPlan.audit_item.all().delete()
        for item in allvalue:
            audit_item = InternalAuditPlanItem.objects.create(month=item['month'])
            audit_item.plan_date_of_audit = item['plan_date_of_audit']
            audit_item.actual_date_of_audit = item['actual_date_of_audit']
            audit_item.save()
            internanal_audtPlan.audit_item.add(audit_item)
        internanal_audtPlan.save()




    context = {
        'form': form,
        'form1': form1,
        'form2': form2,
        'users': users,
        'audit_plan':audit_plan
    }
    return render(request, "update_internalauditplan.html", context)

@login_required
def create_internalauditnon_conformity(request):
    form = InternalAuditNonConformityForm()
    users = User.objects.all()
    form1 = InternalAuditSignatureAndNameForm()
    if request.method == "POST":
        audit_no = request.POST.get('audit_no')
        date_of_audit = request.POST.get('date_of_audit')
        department = request.POST.get('department')
        area = request.POST.get('area')
        auditor = request.POST.get('auditor')
        auditee = request.POST.get('auditee')
        nonconformence_clause_no = request.POST.get('nonconformence_clause_no')
        prepared_by = request.POST.get('prepared_by')
        print(">>>>>", prepared_by)
        auditeesign = request.POST.get('auditeesign')
        # auditee = request.POST.get('auditee')
        auditorsign = request.POST.get('auditorsign')
        auditorsigndate = request.POST.get('auditorsigndate')
        auditeesigndate = request.POST.get('auditeesigndate')

        nonConformity = InternalAuditNonConformity.objects.create(department=department)
        nonConformity.date_of_audit = date_of_audit
        nonConformity.area = area
        nonConformity.nonconformence_clause_no = nonconformence_clause_no
        nonConformity.audit_no = InternalAuditPlan.objects.get(id=audit_no)
        nonConformity.auditor = User.objects.get(id=auditor)
        nonConformity.auditee = User.objects.get(id=auditee)
        nonConformity.prepared_by = User.objects.get(id=prepared_by)
        ##
        nameSign = InternalAuditSignatureAndName.objects.create()
        nameSign.auditeesign = auditeesign
        nameSign.auditeesigndate = auditeesigndate
        nameSign.auditee = User.objects.get(id=auditee)
        nameSign.auditorsign = auditorsign
        nameSign.auditorsigndate = auditorsigndate
        nameSign.auditor = User.objects.get(id=auditor)
        nameSign.save()
        nameSignid = nameSign.id
        nonConformity.nonconformity_observed = InternalAuditSignatureAndName.objects.get(id=nameSignid)

        ##
        nameSignnew = InternalAuditSignatureAndName.objects.create()
        nameSignnew.auditeesign = auditeesign
        nameSignnew.auditeesigndate = auditeesigndate
        nameSignnew.auditee = User.objects.get(id=auditee)
        nameSignnew.save()
        nameSignidneed = nameSignnew.id
        nonConformity.agreedcorrective_action = InternalAuditSignatureAndName.objects.get(id=nameSignidneed)
        nonConformity.save()


    context = {
        'form': form,
        'form1': form1,
        'users': users
    }
    return render(request, "audit/new_internalauditnon_conformity.html", context)


@login_required
def view_internal_auditnon_conformity(request, id):
    audit_plan = InternalAuditNonConformity.objects.get(id=id)
    form = InternalAuditNonConformityForm(instance=audit_plan)

    form1 = InternalAuditSignatureAndNameForm(instance=audit_plan.nonconformity_observed)

    users = User.objects.all()

    context = {
        'form': form,
        'form1': form1,
        'users': users,

    }
    return render(request, "audit/view_internalauditnon_conformity.html", context)

@login_required
def update_internal_auditnon_conformity(request, id):
    audit_plan = InternalAuditNonConformity.objects.get(id=id)
    form = InternalAuditNonConformityForm(instance=audit_plan)

    form1 = InternalAuditSignatureAndNameForm(instance=audit_plan.nonconformity_observed)

    users = User.objects.all()

    if request.method == "POST":
        print(">>>>>>>>>::::", dict(request.POST.items()))
        audit_no = request.POST.get('audit_no')
        date_of_audit = request.POST.get('date_of_audit')
        department = request.POST.get('department')
        area = request.POST.get('area')
        auditor = request.POST.get('auditor')
        auditee = request.POST.get('auditee')
        print("AUdiotors id ::", auditor)
        print("auditee id ::", auditee)
        nonconformence_clause_no = request.POST.get('nonconformence_clause_no')
        prepared_by = request.POST.get('prepared_by')
        print(">>>>>", prepared_by)
        auditeesign = request.POST.get('auditeesign')
        # auditee = request.POST.get('auditee')
        auditorsign = request.POST.get('auditorsign')
        print("auditorsign", auditorsign)
        print("auditeesign", auditeesign)
        auditorsigndate = request.POST.get('auditorsigndate')
        auditeesigndate = request.POST.get('auditeesigndate')

        nonConformity = audit_plan
        nonConformity.department = department
        nonConformity.date_of_audit = date_of_audit
        nonConformity.area = area
        nonConformity.nonconformence_clause_no = nonconformence_clause_no
        nonConformity.audit_no = InternalAuditPlan.objects.get(id=audit_no)
        nonConformity.auditor = User.objects.get(id=auditor)
        nonConformity.auditee = User.objects.get(id=auditee)
        nonConformity.prepared_by = User.objects.get(id=prepared_by)
        ##
        nameSign = InternalAuditSignatureAndName.objects.get(id=audit_plan.nonconformity_observed.id)
        nameSign.auditeesign = auditeesign
        nameSign.auditeesigndate = auditeesigndate
        nameSign.auditee = User.objects.get(id=auditee)
        nameSign.auditorsign = auditorsign
        nameSign.auditorsigndate = auditorsigndate
        nameSign.auditor = User.objects.get(id=auditor)
        nameSign.save()
        # nameSignid = nameSign.id
        # nonConformity.nonconformity_observed = InternalAuditSignatureAndName.objects.get(id=nameSignid)

        ##
        nameSignnew = InternalAuditSignatureAndName.objects.get(id=audit_plan.agreedcorrective_action.id)
        nameSignnew.auditeesign = auditeesign
        nameSignnew.auditeesigndate = auditeesigndate
        nameSignnew.auditee = User.objects.get(id=auditee)
        nameSignnew.save()
        # nameSignidneed = nameSignnew.id
        # nonConformity.agreedcorrective_action = InternalAuditSignatureAndName.objects.get(id=nameSignidneed)
        nonConformity.save()

    context = {
        'form': form,
        'form1': form1,
        'users': users,

    }
    return render(request, "audit/update_internalauditnon_conformity.html", context)

@login_required
def delete_internal_auditnon_conformity(request, id):
    audit = InternalAuditNonConformity.objects.get(id=id).delete()
    return HttpResponseRedirect(request.META.get('HTTP_REFERER'))

@login_required
def create_internalaudit_observationrecord(request):
    form = InternalAuditObservationRecordForm()
    users = User.objects.all()
    form1 = InternalAuditObservationRecordItemsForm()
    form2 = InternalAuditSignatureAndNameForm()
    if request.method == "POST":
        audit_no = request.POST.get('audit_no')
        area_of_audit = request.POST.get('area_of_audit')
        auditor_name = request.POST.get('auditor_name')
        auditee = request.POST.get('auditee')
        date_of_audit = request.POST.get('date_of_audit')
        allvalue = request.POST.getlist('arrayOID[]')
        auditor = request.POST.get('auditor')
        prepared_by = request.POST.get('prepared_by')
        auditorsign = request.POST.get('auditorsign')
        allvalue = json.loads(allvalue[0])
        print(">>>>>>>>>", allvalue)
        auditObs = InternalAuditObservationRecord.objects.create(area_of_audit=area_of_audit)
        auditObs.audit_no = InternalAuditPlan.objects.get(id=audit_no)
        auditObs.auditor_name = User.objects.get(id=auditor_name)
        auditObs.auditee = User.objects.get(id=auditee)
        auditObs.prepared_by = User.objects.get(id=prepared_by)
        auditObs.date_of_audit = date_of_audit

        namesign = InternalAuditSignatureAndName.objects.create(auditor=User.objects.get(id=auditor), auditorsign=auditorsign)
        namesign.save()
        auditObs.name_and_sign = InternalAuditSignatureAndName.objects.get(id=namesign.id)

        for item in allvalue:
            auditobsItem = InternalAuditObservationRecordItems.objects.create(onservation=item['onservation'],
                                                                              remarks=item['remarks'])
            auditobsItem.save()
            auditObs.internal_auditobs_items.add(auditobsItem)
        auditObs.save()







    context = {
        'form': form,
        'form1': form1,
        'form2': form2,
        'users': users
    }
    return render(request, "audit/new_internalaudit_observationrecord.html", context)


@login_required
def view_internalaudit_observationrecord(request, id):
    auditobs = InternalAuditObservationRecord.objects.get(id=id)
    form = InternalAuditObservationRecordForm(instance=auditobs)
    form1 = []
    for item in auditobs.internal_auditobs_items.all():
        axy = InternalAuditObservationRecordItemsForm(instance=item)
        form1.append(axy)
    print(form1)
    users = User.objects.all()
    form2 = InternalAuditSignatureAndNameForm(instance=auditobs.name_and_sign)

    context = {
        'form': form,
        'form1': form1,
        'form2': form2,
        'users': users,
        'auditobs': auditobs

    }
    return render(request, "audit/view_internalaudit_observationrecord.html", context)


@login_required
def update_internalaudit_observationrecord(request, id):
    auditobs = InternalAuditObservationRecord.objects.get(id=id)
    form = InternalAuditObservationRecordForm(instance=auditobs)
    form3 = InternalAuditObservationRecordItemsForm()
    form1 = []
    for item in auditobs.internal_auditobs_items.all():
        axy = InternalAuditObservationRecordItemsForm(instance=item)
        form1.append(axy)
    print(form1)
    users = User.objects.all()
    form2 = InternalAuditSignatureAndNameForm(instance=auditobs.name_and_sign)

    if request.method == "POST":
        audit_no = request.POST.get('audit_no')
        area_of_audit = request.POST.get('area_of_audit')
        auditor_name = request.POST.get('auditor_name')
        auditee = request.POST.get('auditee')
        date_of_audit = request.POST.get('date_of_audit')
        allvalue = request.POST.getlist('arrayOID[]')
        auditor = request.POST.get('auditor')
        prepared_by = request.POST.get('prepared_by')
        # auditorsign = request.POST.get('auditorsign')
        allvalue = json.loads(allvalue[0])
        print(">>>>>>>>>", allvalue)
        auditObsrecord = auditobs
        auditObsrecord.area_of_audit = area_of_audit
        auditObsrecord.audit_no = InternalAuditPlan.objects.get(id=audit_no)
        auditObsrecord.auditor_name = User.objects.get(id=auditor_name)
        auditObsrecord.auditee = User.objects.get(id=auditee)
        auditObsrecord.prepared_by = User.objects.get(id=prepared_by)
        auditObsrecord.date_of_audit = date_of_audit

        namesign = InternalAuditSignatureAndName.objects.get(id=auditobs.name_and_sign.id)
        namesign.auditor = User.objects.get(id=auditor)
        # namesign.auditorsign = auditorsign
        namesign.save()
        # auditObsrecord.name_and_sign = InternalAuditSignatureAndName.objects.get(id=namesign.id)

        for item in allvalue:
            auditobsItem = InternalAuditObservationRecordItems.objects.create(onservation=item['onservation'],
                                                                              remarks=item['remarks'])
            auditobsItem.save()
            auditObsrecord.internal_auditobs_items.add(auditobsItem)
        auditObsrecord.save()

    context = {
        'form': form,
        'form1': form1,
        'form2': form2,
        'form3': form3,
        'users': users,
        'auditobs': auditobs

    }
    return render(request, "audit/update_internalaudit_observationrecord.html", context)

@login_required
def delete_internalaudit_observationrecord(request, id):
    audit = InternalAuditObservationRecord.objects.get(id=id).delete()
    return HttpResponseRedirect(request.META.get('HTTP_REFERER'))

@login_required
def create_auditsummary_report(request):
    form = AuditSummaryReportForm()
    users = User.objects.all()
    form1 = InternalAuditNonConformityForm()
    form2 = AuditSummaryItemForm()
    if request.method == "POST":
        audit_no = request.POST.get('audit_no')
        area = request.POST.get('area')
        date_of_audit = request.POST.get('date_of_audit')
        auditor = request.POST.get('auditor')
        prepared_by = request.POST.get('prepared_by')
        quality_manager = request.POST.get('quality_manager')
        allvalue = request.POST.getlist('arrayOID[]')
        allvalue = json.loads(allvalue[0])
        print(">>>>>>>", allvalue)

        audit_details = InternalAuditNonConformity.objects.create(area=area)
        audit_details.date_of_audit = date_of_audit
        audit_details.auditor = User.objects.get(id=auditor)
        audit_details.audit_no = InternalAuditPlan.objects.get(id=audit_no)
        audit_details.save()
        ###
        auditSummary = AuditSummaryReport.objects.create(audit_no=InternalAuditNonConformity.objects.get(id=audit_details.id))
        auditSummary.prepared_by = User.objects.get(id=prepared_by)
        auditSummary.quality_manager = User.objects.get(id=quality_manager)

        for item in allvalue:
            summaryitems = AuditSummaryItem.objects.create(clause_no=item['clause_no'])
            summaryitems.nonconformence_details = item['nonconformence_details']
            summaryitems.action_decided = item['action_decided']
            summaryitems.actualdateof_completion = item['actualdateof_completion']
            summaryitems.remarks = item['remarks']
            summaryitems.save()
            auditSummary.auditsummary_items.add(summaryitems)
        auditSummary.save()

    context = {
        'form': form,
        'form1': form1,
        'form2': form2,
        'users': users
    }
    return render(request, "audit/new_auditsummary_report.html", context)

@login_required
def view_auditsummary_report(request, id):
    auditSummary = AuditSummaryReport.objects.get(id=id)
    form = AuditSummaryReportForm(instance=auditSummary)
    form1 = InternalAuditNonConformityForm(instance=auditSummary.audit_no)
    form2 = []
    for item in auditSummary.auditsummary_items.all():
        axy = AuditSummaryItemForm(instance=item)
        form2.append(axy)
    print(form1)
    users = User.objects.all()

    context = {
        'form': form,
        'form1': form1,
        'form2': form2,
        'users': users,
        'auditSummary': auditSummary

    }
    return render(request, "audit/view_auditsummary_report.html", context)

@login_required
def update_auditsummary_report(request, id):
    auditSummary = AuditSummaryReport.objects.get(id=id)
    idNeed = auditSummary
    form = AuditSummaryReportForm(instance=auditSummary)
    form1 = InternalAuditNonConformityForm(instance=auditSummary.audit_no)
    form2 = []
    form3 = AuditSummaryItemForm()
    for item in auditSummary.auditsummary_items.all():
        axy = AuditSummaryItemForm(instance=item)
        form2.append(axy)
    print(form1)
    users = User.objects.all()

    if request.method == "POST":
        audit_no = request.POST.get('audit_no')
        area = request.POST.get('area')
        date_of_audit = request.POST.get('date_of_audit')
        auditor = request.POST.get('auditor')
        prepared_by = request.POST.get('prepared_by')
        quality_manager = request.POST.get('quality_manager')
        allvalue = request.POST.getlist('arrayOID[]')
        allvalue = json.loads(allvalue[0])
        print(">>>>>>>", allvalue)
        audit_details = auditSummary.audit_no

        audit_details.area = area
        audit_details.date_of_audit = date_of_audit
        audit_details.auditor = User.objects.get(id=auditor)
        audit_details.audit_no = InternalAuditPlan.objects.get(id=audit_no)
        audit_details.save()
        ###
        # auditSummary =
        auditSummary = AuditSummaryReport.objects.get(audit_no=InternalAuditNonConformity.objects.get(id=audit_details.id))
        auditSummary.prepared_by = User.objects.get(id=prepared_by)
        auditSummary.quality_manager = User.objects.get(id=quality_manager)

        for item in allvalue:
            summaryitems = AuditSummaryItem.objects.create(clause_no=item['clause_no'])
            summaryitems.nonconformence_details = item['nonconformence_details']
            summaryitems.action_decided = item['action_decided']
            summaryitems.actualdateof_completion = item['actualdateof_completion']
            summaryitems.remarks = item['remarks']
            summaryitems.save()
            auditSummary.auditsummary_items.add(summaryitems)
        auditSummary.save()

    context = {
        'form': form,
        'form1': form1,
        'form2': form2,
        'form3': form3,
        'users': users,
        'idNeed': idNeed

    }
    return render(request, "audit/update_auditsummary_report.html", context)

@login_required
def delete_auditsummary_report(request, id):
    audit = AuditSummaryReport.objects.get(id=id).delete()
    return HttpResponseRedirect(request.META.get('HTTP_REFERER'))




def addInstrument(request):
    form = addInstrumentForm()

    context = {
        'form': form,
    }
    return render(request, "add-instrument.html", context)

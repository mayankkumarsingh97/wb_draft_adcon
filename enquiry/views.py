from django.shortcuts import render
from enquiry.models import*
from django.http import HttpResponseRedirect
from quotation.models import*
from job.models import*
from job.forms import *
from enquiry.forms import *
from uuc.models import UUCMaster
import json
# Create your views here.
from django.contrib.auth.decorators import login_required
import django.utils.timezone as timezone
monthN = timezone.now().month
yearN = timezone.now().year
todayN = timezone.now().day
dayN = timezone.now().day
@login_required
def enquirydashboard(request):
    enquiryN = Enquiry.objects.filter(is_active=True).count()
    enquiryM = Enquiry.objects.filter(created_on__month=monthN).count()
    enquiryC = Enquiry.objects.filter(is_active=False).count()
    quotationN = Quotation.objects.filter(is_approved=True).count()
    if request.user.is_admin == True:
       enquiry = Enquiry.objects.all()
    else:
        enquiry=  Enquiry.objects.filter(created_by=request.user)
        
    lead = Lead.objects.all()
    opportunity = Opportunity.objects.all()
    enquiry = Enquiry.objects.all()

    context={
    'enquiryM':enquiryM,
    'enquiryC':enquiryC,
    'quotationN':quotationN,
    'enquiryN':enquiryN,
    # 'enquiry':enquiry,
    'lead':lead,
    'opportunity':opportunity,
    'enquiry':enquiry
    }
    return render(request,"enquirydashboard.html",context)
@login_required
def enqleadcreate(request):
    form = EnquiryForm()
    if request.method=="POST":
        lead= request.POST.get('Lead')
        JobItems = request.POST.getlist('JobItems')
        is_active = request.POST.get('is_active')
        enquiry = Enquiry.objects.create(LeadDetails=Lead.objects.get(id=lead))
        lead = Lead.objects.get(id=lead)
        lead.is_active=False
        lead.save()
        enquiry.name = lead.title +" "+ lead.first_name +" "+ lead.last_name
        enquiry.email = lead.email
        enquiry.phone = lead.phone
        enquiry.status =lead.status
        enquiry.source =lead.source
        enquiry.address_line=lead.address_line
        enquiry.street=lead.street
        enquiry.city=lead.city
        enquiry.state=lead.state
        enquiry.postcode=lead.postcode
        enquiry.country=lead.country
        enquiry.save()
        enquiry.is_active = True

        enquiry.save()
    context={
        'form':form
    }
    return render(request,"enquirycrud/Lead/enqleadcreate.html",context)



@login_required
def enqoppcreate(request):
    form = EnquiryForm()
    if request.method=="POST":
        Opportunity= request.POST.get('Opportunity')
        JobItems = request.POST.getlist('JobItems')
        is_active = request.POST.get('is_active')
        eniquiry = Enquiry.objects.create(OpportunityDetails=Opportunity.objects.get(id=Opportunity))
        opportunity = Opportunity.objects.get(id=id)
        opportunity.is_active=False
        opportunity.save()
        eniquiry.name = opportunity.name
        enquiry.email = opportunity.email
        enquiry.phone = opportunity.phone
        eniquiry.status =opportunity.status
        eniquiry.source =opportunity.source
        eniquiry.address_line=opportunity.address_line
        eniquiry.street=opportunity.street
        eniquiry.city=opportunity.city
        eniquiry.state=opportunity.state
        eniquiry.postcode=opportunity.postcode
        eniquiry.country=opportunity.country
        eniquiry.save()
        if active == 'on':
            eniquiry.is_active = True
        else:
            eniquiry.is_active = False

        for item in tags:
            eniquiry.JobItems.add(JobItems.objects.get(id=item))
            eniquiry.save()
        eniquiry.save()
    context={
        'form':form
    }
    return render(request,"enquirycrud/Opportunity/enqoppcreate.html",context)


@login_required
def enqacccreate(request):
    form = EnquiryForm()
    if request.method=="POST":
        Account= request.POST.get('Account')
        JobItems = request.POST.getlist('JobItems')
        is_active = request.POST.get('is_active')
        eniquiry = Enquiry.objects.create(AccountDetails=Account.objects.get(id=Account))
        account = Account.objects.get(id=id)
        account.is_active=False
        account.save()
        eniquiry.name = account.name
        enquiry.email = account.email
        enquiry.phone = account.phone
        eniquiry.status =account.status
        eniquiry.source =account.source
        eniquiry.address_line=account.address_line
        eniquiry.street=account.street
        eniquiry.city=account.city
        eniquiry.state=account.state
        eniquiry.postcode=account.postcode
        eniquiry.country=account.country
        eniquiry.save()
        if active == 'on':
            eniquiry.is_active = True
        else:
            eniquiry.is_active = False

        for item in tags:
            eniquiry.JobItems.add(JobItems.objects.get(id=item))
            eniquiry.save()
        eniquiry.save()
    context={
        'form':form
    }
    return render(request,"enquirycrud/Account/enqacccreate.html",context)
# __________________________________________________________lead-Enquiry____________________________________________________________________________________-


@login_required
def enqnewcreate(request):

    if 'term' in request.GET:
        qs = Enquiry.objects.filter(Q(meta__icontains=request.GET.get('term')) )[:10]
        newenq = list()
        for jobs in qs:
            newenq.append(jobs.meta)
        return JsonResponse(newenq, safe=False)

    forming = Enquiry.objects.filter(meta=request.GET.get('q')).last()
    # form1 = JobItemsForm()
    form1 = EnquiryItemForm()
    ints = UUCMaster.objects.all()
    form = EnquiryForm()
    if request.method=="POST":
        # name= request.POST.get('name')
        company_name= request.POST.get('company_name')
        print("company_name",company_name )
        email= request.POST.get('email')
        phone= request.POST.get('phone')
        address_line=request.POST.get('address_line')
        # created_by=request.POST.get('created_by')
        created_by=request.user
        print("created by iss", created_by)
        street=request.POST.get('street')
        city=request.POST.get('city')
        state=request.POST.get('state')
        postcode=request.POST.get('postcode')
        country = request.POST.get('country')
        Jobs = request.POST.getlist('arrayOID[]')
        allvalue = request.POST.getlist('arrayOID[]')
        allvalueN = request.POST.getlist('arrayOIN[]')
        print(allvalueN,'dasdsadsadkjdsdafjhksdfsakjhd')
        # JobItems = json.loads(Jobs[0])
        # eniquiry = Enquiry.objects.create(name=name)
        eniquiry = Enquiry.objects.create(company_name=company_name)

        eniquiry.email=email
        eniquiry.phone=phone
        eniquiry.address_line=address_line
        eniquiry.street=street
        eniquiry.city=city
        eniquiry.state=state
        eniquiry.postcode=postcode
        eniquiry.country=country
        eniquiry.created_by= User.objects.get(username=created_by)
        eniquiry.is_active = True

        allvalue = json.loads(allvalue[0])
        print(allvalue)
        for item in allvalue:
            enquiryitems= EnquiryItem.objects.create(itemName = UUCMaster.objects.get(id=item['itemName']))
            enquiryitems.qty = item['qty']
            enquiryitems.unit_price = item['unit_price']
            enquiryitems.save()

            eniquiry.enquiryItem.add(enquiryitems)
            eniquiry.save()
        eniquiry.save()
        allvalueN = json.loads(allvalueN[0])
        for item in allvalueN:
            new_instr = UUCMaster.objects.create(instrument_name=item['itemName']).id
            enquiryitems= EnquiryItem.objects.create(itemName=UUCMaster.objects.get(id=new_instr))
            enquiryitems.qty = item['qty']
            enquiryitems.unit_price = item['unit_price']
            enquiryitems.save()

            eniquiry.enquiryItem.add(enquiryitems)
            eniquiry.save()
        eniquiry.save()
    context={
        'form':form,
        'forming':forming,
        'form1':form1,
        'ints':ints
    }
    return render(request,"enquirycrud/New/enqnewcreate.html",context)


#__________________________________________________ update _________________________________________________________________

@login_required
def enqleadupdate(request,id):
    eniquiry = Enquiry.objects.get(id=id)
    lead = Lead.objects.all()
    jobs = JobItems.objects.all()

    form = EnquiryForm()
    if request.method=="POST":
        Lead= request.POST.get('Lead')
        JobItems = request.POST.getlist('JobItems')
        is_active = request.POST.get('is_active')
        eniquiry = Enquiry.objects.get(id=id)
        eniquiry.LeadDetails=Lead.objects.get(id=Lead)
        if active == 'on':
            eniquiry.is_active = True
        else:
            eniquiry.is_active = False

        for item in tags:
            eniquiry.JobItems.add(JobItems.objects.get(id=item))
            eniquiry.save()
        eniquiry.save()
    context={
        'form':form,
        'eniquiry':eniquiry,
        'lead':lead,
        'jobs':jobs

    }
    return render(request,"enquirycrud/Lead/enqleadupdate.html",context)



@login_required
def enqoppupdate(request,id):
    opportunity=Opportunity.objects.all()
    eniquiry = Enquiry.objects.get(id=id)
    jobs = JobItems.objects.all()
    form = EnquiryForm()
    if request.method=="POST":
        Opportunity= request.POST.get('Opportunity')
        JobItems = request.POST.getlist('JobItems')
        active = request.POST.get('is_active')
        eniquiry = Enquiry.objects.get(id=id)
        eniquiry.OpportunityDetails=Opportunity.objects.get(id=id)
        if active == 'on':
            eniquiry.is_active = True
        else:
            eniquiry.is_active = False

        for item in tags:
            eniquiry.JobItems.add(JobItems.objects.get(id=item))
            eniquiry.save()
        eniquiry.save()
    context={
        'form':form,
        'enquiry':enquiry,
        'jobs':jobs,
        'opportunity':opportunity
    }
    return render(request,"enquirycrud/Opportunity/enqoppupdate.html",context)


@login_required
def enqaccupdate(request,id):
    account=Account.objects.all()
    eniquiry = Enquiry.objects.get(id=id)
    jobs = JobItems.objects.all()
    form = EnquiryForm()
    if request.method=="POST":
        Account= request.POST.get('Account')
        JobItems = request.POST.getlist('JobItems')
        active = request.POST.get('is_active')
        eniquiry = Enquiry.objects.get(id=id)
        enquiry.AccountDetails=Account.objects.get(id=Account)
        if active == 'on':
            eniquiry.is_active = True
        else:
            eniquiry.is_active = False

        for item in tags:
            eniquiry.JobItems.add(JobItems.objects.get(id=item))
            eniquiry.save()
        eniquiry.save()
    context={
        'form':form,
        'enquiry':enquiry,
        'jobs':jobs,
        'opportunity':opportunity
    }
    return render(request,"enquirycrud/Account/enqaccupdate.html",context)
# __________________________________________________________lead-Enquiry____________________________________________________________________________________-

@login_required
def enqnewupdate(request,id):
    eniquiry = Enquiry.objects.get(id=id)
    enquiry = Enquiry.objects.get(id=id)
    # enq_item = EnquiryItem.objects.all()
    instru = enquiry.enquiryItem.all()
    form1 = EnquiryItemForm()
    ints = UUCMaster.objects.all()
    form = EnquiryForm(instance=eniquiry)
    if request.method=="POST":
        # name= request.POST.get('name')
        company_name= request.POST.get('company_name')
        email= request.POST.get('email')
        phone= request.POST.get('phone')
        address_line=request.POST.get('address_line')
        print(address_line)
        street=request.POST.get('street')
        city=request.POST.get('city')
        state=request.POST.get('state')
        postcode=request.POST.get('postcode')
        country = request.POST.get('country')
        Jobs = request.POST.getlist('arrayOID[]')
        allvalue = request.POST.getlist('arrayOID[]')

        JobItems = json.loads(Jobs[0])
        # eniquiry = Enquiry.objects.create(name=name)


        eniquiry.email=email
        # eniquiry.name=name
        eniquiry.company_name=company_name
        eniquiry.phone=phone
        eniquiry.address_line=address_line
        eniquiry.street=street
        eniquiry.city=city
        eniquiry.state=state
        eniquiry.postcode=postcode
        eniquiry.country=country
        eniquiry.is_active = True

        allvalue = json.loads(allvalue[0])
        eniquiry.enquiryItem.all().delete()
        # print(eniquiry.enquiryItem.all())
        # print(allvalue)
        for item in allvalue:
            enquiryitems= EnquiryItem.objects.create(itemName = UUCMaster.objects.get(id=item['itemName']))
            enquiryitems.qty = item['qty']
            enquiryitems.unit_price = item['unit_price']
            enquiryitems.save()

            eniquiry.enquiryItem.add(enquiryitems)
            eniquiry.save()
        eniquiry.save()
    # jobs = JobItems.objects.all()
    # form = EnquiryForm()
    # if request.method=="POST":
    #     name= request.POST.get('name')
    #     email= request.POST.get('email')
    #     address_line=request.POST.get('address_line')
    #     street=request.POST.get('street')
    #     city=request.POST.get('city')
    #     state=request.POST.get('state')
    #     postcode=request.POST.get('postcode')
    #     country=request.POST.get('country')
    #     # JobItems = request.POST.getlist('JobItems')
    #     active = request.POST.get('is_active')
    #     eniquiry = Enquiry.objects.get(id=id)
    #     eniquiry.name=name
    #     eniquiry.email=email
    #     eniquiry.phone=phone
    #     eniquiry.address_line=address_line
    #     eniquiry.street=street
    #     eniquiry.city=city
    #     eniquiry.state=state
    #     eniquiry.postcode=postcode
    #     eniquiry.country=country
    #     if active == 'on':
    #         eniquiry.is_active = True
    #     else:
    #         eniquiry.is_active = False
    #
    #     for item in JobItems:
    #         eniquiry.JobItems.add(JobItems.objects.get(id=item))
    #         eniquiry.save()
    #     eniquiry.save()
    context={
        'form':form,
        'eniquiry':eniquiry,
        'enquiry': enquiry,
        'form1': form1,
        'ints': ints,
        'instru':instru
        # 'jobs':jobs,
    }
    return render(request,"enquirycrud/New/enqnewupdate.html",context)


#__________________________________________________ view _________________________________________________________________

@login_required
def enqleadview(request,id):
    eniquiry = Enquiry.objects.get(id=id)
    lead = Lead.objects.all()
    jobs = JobItems.objects.all()

    form = EnquiryForm()
    context={
        'form':form,
        'eniquiry':eniquiry,
        'lead':lead,
        'jobs':jobs

    }
    return render(request,"enquirycrud/Lead/enqleadview.html",context)



@login_required
def enqoppview(request,id):
    opportunity=Opportunity.objects.all()
    eniquiry = Enquiry.objects.get(id=id)
    jobs = JobItems.objects.all()
    form = EnquiryForm()
    context={
        'form':form,
        'enquiry':enquiry,
        'jobs':jobs,
        'opportunity':opportunity
    }
    return render(request,"enquirycrud/Opportunity/enqoppview.html",context)


@login_required
def enqaccview(request,id):
    account=Account.objects.all()
    eniquiry = Enquiry.objects.get(id=id)
    jobs = JobItems.objects.all()
    form = EnquiryForm()
    context={
        'form':form,
        'enquiry':enquiry,
        'jobs':jobs,
        'opportunity':opportunity
    }
    return render(request,"enquirycrud/Account/enqaccview.html",context)

@login_required
def enqnewview(request,id):
    eniquiry = Enquiry.objects.get(id=id)
    print(eniquiry)
    enquiry = Enquiry.objects.get(id=id)
    instru = enquiry.enquiryItem.all()
    form1 = EnquiryItemForm()
    ints = UUCMaster.objects.all()
    form = EnquiryForm(instance=eniquiry)
    # if request.method=="POST":
    #     name= request.POST.get('name')
    #     email= request.POST.get('email')
    #     phone= request.POST.get('phone')
    #     address_line=request.POST.get('address_line')
    #     street=request.POST.get('street')
    #     city=request.POST.get('city')
    #     state=request.POST.get('state')
    #     postcode=request.POST.get('postcode')
    #     country = request.POST.get('country')
    #     Jobs = request.POST.getlist('arrayOID[]')
    #     allvalue = request.POST.getlist('arrayOID[]')
    #     JobItems = json.loads(Jobs[0])
    #     eniquiry = Enquiry.objects.create(name=name)
    #
    #     eniquiry.email=email
    #     eniquiry.phone=phone
    #     eniquiry.address_line=address_line
    #     eniquiry.street=street
    #     eniquiry.city=city
    #     eniquiry.state=state
    #     eniquiry.postcode=postcode
    #     eniquiry.country=country
    #     eniquiry.is_active = True
    #
    #     allvalue = json.loads(allvalue[0])
    #     for item in allvalue:
    #         enquiryitems= EnquiryItem.objects.create(itemName = UUCMaster.objects.get(id=item['itemName']))
    #         enquiryitems.qty = item['qty']
    #         enquiryitems.unit_price = item['unit_price']
    #
    #         eniquiry.enquiryItem.add(enquiryitems)
    #         eniquiry.save()

    context={
        'form':form,
        'eniquiry':eniquiry,

        'enquiry': enquiry,
        'form1': form1,
        'ints': ints,
        'instru': instru

    }
    return render(request,"enquirycrud/New/enqnewview.html",context)


@login_required
def deletenewEnquiry(request,id):
    enquiry = Enquiry.objects.get(id=id)
    enquiry.delete()
    return HttpResponseRedirect(request.META.get('HTTP_REFERER'))



#******************************
#********PushEnquiryTOQuotation**********************
#******************************

@login_required
def pushenquirytoquations(request, id):
    # quotation = Quotation.objects.get(id=id)

    # woToPush = workingorder(account=quotation.account,contact=quotation.contact )
    #
    # for item in quotation.wo_item.all():
    #     m2m_field = woItem.add(item)
    #     woToPush.save()
    # eniquiry = Enquiry.objects.get(id=id)
    # jobs = JobItems.objects.all()
    enquiry = Enquiry.objects.get(id=id)
    quotation = Quotation.objects.get(id=id)
    woToPush = Quotation(account=quotation.account, contact=quotation.contact)

    for item in quotation.quotationItem.all():
        iNeed = woItem.add(itemName=quotation.itemName, qty=quotation.qty, unit_price=quotation.unit_price)
        woToPush.wo_item.add(iNeed)
    form = workingorderForm(instance=woToPush)
    form1 = woItemForm()
    ints = UUCMaster.objects.all()
    if request.method == "POST":
        # company_name = request.POST.get('company_name')
        working_status = request.POST.get('working_status')
        priorities = request.POST.get('priorities')
        contact = request.POST.get('contact')
        account = request.POST.get('account')
        print(request.POST.get('contact'))
        print(contact)
        assigned_to = request.POST.get('assigned_to')
        quotation = request.POST.get('quotation')
        print("--------------------")
        # instrument = request.POST.getlist('instrument')
        # work_file = request.FILES.get('work_file')
        allvalue = request.POST.getlist('arrayOID[]')
        print("--------------------")
        allvalue = json.loads(allvalue[0])
        print("--------------------")
        accountN = Account.objects.get(id=int(account))
        working = workingorder.objects.create(account=accountN)
        working.working_status = working_status
        working.priorities=priorities
        working.job = Jobs.objects.create(client=accountN)
        working.contact = Contact.objects.get(id= int(contact))
        print("--------------------")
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

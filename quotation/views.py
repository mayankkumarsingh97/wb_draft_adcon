from django.shortcuts import render
from quotation.models import*
from opportunity.models import*
from job.models import*
from quotation.forms import *
from leads.models import*
from enquiry.models import *
from uuc.models import UUCMaster
# Create your views here.


from django.contrib.auth.decorators import login_required
import json
@login_required
def quotationdashboard(request):
    if request.user.is_admin == True:
       quote = Quotation.objects.all().order_by('-id')
    else:
       quote = Quotation.objects.filter(created_by=request.user).order_by('-id')
    # print(quote)
    sent = Quotation.objects.filter(is_sent=True).count()
    sentN = Quotation.objects.filter(is_sent=False).count()
    openjob = Quotation.objects.filter(is_approved=False).count()
    if request.user.is_admin == True:
       active_quote = Quotation.objects.filter(is_converted=False).order_by('-id')
    else:
      active_quote =Quotation.objects.filter(is_converted=False, created_by=request.user)
    context={
    'quote':quote,
    'sent':sent,
    'sentN':sentN,
    'openjob':openjob,
     'active_quote':active_quote

    }
    return render(request,"quotation/quotationdashboard.html",context)

@login_required
def newQuotation(request):
    quolist = Quotation.objects.all()
    form1 = QuotationItemForm()
    act = Account.objects.all()
    xy = Address.objects.all()




    ints = UUCMaster.objects.all()
    print(ints)
    form = QuotationForm()
    if request.method=="POST":

            ref_no= request.POST.get('ref_no')
            print('------------------------------------------------------')
            contact= request.POST.get('contact')
            print("contact", contact)
            account=request.POST.get('account')
            calibration_address=request.POST.get('calibration_address')
            print("accnt........................", calibration_address)
            work_date=request.POST.get('work_date')
            discount=request.POST.get('discount')
            print("workdate test",work_date)
            conveyance=request.POST.get('conveyance')
            print("wwwwwwwwwwwwwwwwww",conveyance)
            remarks=request.POST.get('remarks')

            # jobitems=request.POST.getlist('jobitems')
            comment=request.POST.get('comment')
            # is_approved=request.POST.get('is_approved')
            allvalue = request.POST.getlist('arrayOID[]')
            allvalueN = request.POST.getlist('arrayOIN[]')
            print(allvalue)
            print(allvalueN)

            quotation = Quotation.objects.create(ref_no=ref_no)
            # quotation.opportunity=Opportunity.objects.get(id=opportunity)
            # quotation.work_date=work_date
            # for item in jobitems:
            #         quotation.jobitems.add(JobItems.objects.get(id=item))
            #         quotation.save()

            quotation.comment=comment
            quotation.contact_name= Account.objects.get(id=account).contact_name
            quotation.discount=discount
            quotation.calibration_address= Address.objects.get(id=calibration_address).shipping_address
            print("calibration address",quotation.calibration_address)
            quotation.conveyance=conveyance
            print("11111111111111111",quotation.conveyance)
            quotation.account=Account.objects.get(id=account)

            quotation.work_date=work_date
            quotation.remarks=remarks
            quotation.created_by=request.user
            # quotation.created_on=work_date
            # quotation.contact = Contact.objects.get(id=contact)
            print(request.POST)
            # if is_approved == 'on':
            #     quotation.is_approved = True
            # else:
            #     quotation.is_approved = False
            quotation.save()
            allvalue = json.loads(allvalue[0])
            for items in allvalue:
                quotationitems = QuotationItem.objects.create(itemName=UUCMaster.objects.get(id=items['itemName']))

                quotationitems.qty = items['qty']
                quotationitems.unit_price = items['unit_price']
                quotationitems.save()
                quotation.quotationItem.add(quotationitems)
                # quotation.quotationItem.add(UUCMaster.objects.get(id=quotationitems))
                quotation.save()
            allvalueN = json.loads(allvalueN[0])
            for items in allvalueN:
                 new_instr = UUCMaster.objects.create(instrument_name=items['itemName']).id
                 print(new_instr,"sdfsksadasjkakjhafklhfaklhfa")
                 quotationitems = QuotationItem.objects.create(itemName=UUCMaster.objects.get(id=new_instr))
                 quotationitems.qty = items['qty']
                 quotationitems.unit_price = items['unit_price']
                 quotationitems.save()
                 quotation.quotationItem.add(quotationitems)
                 # quotation.quotationItem.add(UUCMaster.objects.get(id=quotationitems))
                 quotation.save()
    context={
        'quolist':quolist,
        'form1':form1,
        'form':form,
        'ints':ints,
        'act': act,
        'xy':xy

    }
    return render(request,"newquotation.html",context)


@login_required
def updateQuotation(request,id):
    saveT = 'saveT'
    submitT = 'submitT'
    quotation_status = Quotation_Status
    quotation = Quotation.objects.get(id=int(id))
    x = quotation.created_by
    print(x,"testtttt")
    # user = User.objects.get(username=x)
    user = request.user
    print(user,"ghhgghghhg")
    # submit = Quotation.objects.all()
    # save = Quotation.objects.filter(is_active='True' && ready_for_approval =='True'&& )
    opportunities=Opportunity.objects.all()
    jobs = JobItems.objects.all()
    form = QuotationForm(instance=quotation)
    form1 = QuotationItemForm()
    ints = UUCMaster.objects.all()
    instru = quotation.quotationItem.all()
    if request.method=="POST":
        submitT = request.POST.get('submitT')
        print('SATTTT', submitT)
        ref_no= request.POST.get('ref_no')
        opportunity=request.POST.get('opportunity')
        print("check", opportunity)
        date=request.POST.get('date')
        work_date = request.POST.get('work_date')
        cal_address = request.POST.get('cal_address')
        jobitems=request.POST.getlist('jobitems')
        comment=request.POST.get('comment')
        discount = request.POST.get('discount')
        conveyance = request.POST.get('conveyance')

        print("check dict", discount)
        buuton = request.POST.get("Submit")
        print("button data working", buuton)
        buuton1 = request.POST.get('Save')
        print("button111 data working", buuton1)
        buuton2 = request.POST.get('Reject')
        print("button222 data working", buuton2)

        buuton3 = request.POST.get('Cancel')
        print("button333 data working", buuton3)
        quotation_status=request.POST.get('quotation_status')
        print(quotation_status,'sadsadsfsfhkhfsjkhfsfh')
        account=request.POST.get('account')
        print("account test", account)

        is_approved=request.POST.get('is_approved')
        allvalue = request.POST.getlist('arrayOID[]')
        allvalueN = request.POST.getlist('arrayOIN[]')
        quotation = Quotation.objects.get(id=id)

        quotation.ref_no=ref_no
        quotation.discount=discount
        quotation.cal_address=cal_address
        print("cal_address",quotation.cal_address)
        quotation.conveyance=conveyance
        quotation.work_date = work_date
        quotation.quotation_status =quotation_status
        quotation.account = Account.objects.get(id=account)
        print("account check", account)
        print(work_date)
        quotation.contact_name= Account.objects.get(id=account).contact_name

        # quotation.opportunity=Opportunity.objects.get(id=id)
        # quotation.date=date

        allvalue = json.loads(allvalue[0])
        quotation.quotationItem.all().delete()
        print(allvalue)
        for items in allvalue:
            quotationitems = QuotationItem.objects.create(itemName=UUCMaster.objects.get(id=items['itemName']))

            quotationitems.qty = items['qty']
            quotationitems.unit_price = items['unit_price']
            quotationitems.save()
            quotation.quotationItem.add(quotationitems)
            # quotation.quotationItem.add(UUCMaster.objects.get(id=quotationitems))
            quotation.save()
        allvalueN = json.loads(allvalueN[0])
        for items in allvalueN:
             new_instr = UUCMaster.objects.create(instrument_name=items['itemName']).id
             print(new_instr,"sdfsksadasjkakjhafklhfaklhfa")
             quotationitems = QuotationItem.objects.create(itemName=UUCMaster.objects.get(id=new_instr))
             quotationitems.qty = items['qty']
             quotationitems.unit_price = items['unit_price']
             quotationitems.save()
             quotation.quotationItem.add(quotationitems)
             # quotation.quotationItem.add(UUCMaster.objects.get(id=quotationitems))
             quotation.save()
        # for item in allvalue:
        #     try:
        #         qutitem = QuotationItem.objects.get(itemName = UUCMaster.objects.get(id=item['itemName']))
        #         qutitem.qty = item['qty']
        #         qutitem.unit_price = item['unit_price']
        #         qutitem.save()
        #     except:
        #         qutitem = QuotationItem.objects.create(itemName=UUCMaster.objects.get(id=item['itemName']))
        #
        #         qutitem.qty = item['qty']
        #         qutitem.unit_price = item['unit_price']
        #         qutitem.save()
        #
        #         quotation.quotationItem.add(qutitem)
        #         quotation.save()

        quotation.comment=comment
        if is_approved == 'on':
            quotation.is_approved = True
        else:
            quotation.is_approved = False
        quotation.save()
        # for submit
        if submitT=='submitT':
            quotation.ready_for_approval = True
            if request.user.is_admin:
                quotation.is_approved=True


        # for save

        #for cancell
        # else button3 !=None:
        #     return redirect('quotation:quotationdashboard')
        quotation.save()




    context={
        'form':form,
        'quotation':quotation,
        'opportunities':opportunities,
        'jobs':jobs,
        'form1': form1,
        'ints': ints,
        # 'quotation_status':quotation_status,
        'instru' :instru,
        'user':user,
        'saveT': saveT,
        'submitT': submitT
    }
    return render(request,"updatequotation.html",context)

@login_required
def viewQuotation(request,id):
    quotation = Quotation.objects.get(id=id)
    print("id check ", id)
    print(quotation)
    opportunities=Opportunity.objects.all()
    enquiry=Enquiry.objects.all()
    # jobs = JobItems.object.all()
    form = QuotationForm(instance=quotation)
    form1 = QuotationItemForm()
    ints = UUCMaster.objects.all()
    instru = quotation.quotationItem.all()
    # iw = Quotation.objects.all()



    context={
        'form':form,
        'quotation':quotation,
        'opportunities':opportunities,
        'enquiry':enquiry,
        'form1': form1,
        'ints': ints,
        'instru' : instru,
         # 'iw':iw
    }
    return render(request,"viewquotation.html",context)

@login_required
def deleteQuotation(request,id):
    quotation = Quotation.objects.get(id=id)
    quotation.delete()
    return HttpResponseRedirect(request.META.get('HTTP_REFERER'))




#*****************************************
#*****************************************
#*****************************************
#*****************************************
#*****************************************
#*****************************************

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


from workorder.models import workingorder, woItem
from workorder.forms import workingorderForm, woItemForm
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
#
# @login_required
# def pushtoworkorder(request, id):
#     quotation = Quotation.objects.get(id=id)
#     # woToPush = workingorder(account=quotation.account,contact=quotation.contact )
#     #
#     # for item in quotation.wo_item.all():
#     #     m2m_field = woItem.add(item)
#     #     woToPush.save()
#     # eniquiry = Enquiry.objects.get(id=id)
#     # jobs = JobItems.objects.all()
#     quotation = Quotation.objects.get(id=id)
#     woToPush = workingorder(account=quotation.account, contact=quotation.contact)
#
#     for item in quotation.quotationItem.all():
#         iNeed = woItem.add(itemName=quotation.itemName, qty=quotation.qty, unit_price=quotation.unit_price)
#         woToPush.wo_item.add(iNeed)
#     form = workingorderForm(instance=woToPush)
#     form1 = woItemForm()
#     ints = UUCMaster.objects.all()
#     if request.method == "POST":
#         # company_name = request.POST.get('company_name')
#         working_status = request.POST.get('working_status')
#         priorities = request.POST.get('priorities')
#         contact = request.POST.get('contact')
#         account = request.POST.get('account')
#         print(request.POST.get('contact'))
#         print(contact)
#         assigned_to = request.POST.get('assigned_to')
#         quotation = request.POST.get('quotation')
#         print("--------------------")
#         # instrument = request.POST.getlist('instrument')
#         # work_file = request.FILES.get('work_file')
#         allvalue = request.POST.getlist('arrayOID[]')
#         print("--------------------")
#         allvalue = json.loads(allvalue[0])
#         print("--------------------")
#         accountN = Account.objects.get(id=int(account))
#         working = workingorder.objects.create(account=accountN)
#         working.working_status = working_status
#         working.priorities=priorities
#         working.job = Jobs.objects.create(client=accountN)
#         working.contact = Contact.objects.get(id= int(contact))
#         print("--------------------")
#         try:
#             working.account = Account.objects.get(id= account)
#         except:
#             pass
#         okT = User.objects.get(id= assigned_to)
#         working.assigned_to.add(okT)
#         working.quotation = Quotation.objects.get(id= quotation)
#
#         for item in  allvalue:
#                 instr = woItem.objects.create(itemName=UUCMaster.objects.get(id=item['itemName']))
#                 instr.qty = item['qty']
#                 instr.unit_price = item['unit_price']
#                 instr.save()
#                 working.wo_item.add(instr)
#                 working.save()
#
#         working.save()
#
#
#
#
#
#     context={
#         'form':form,
#         'form1':form1,
#         'ints': ints
#         # 'jobs':jobs,
#     }
#     return render(request,"add-workorder.html",context)



from django.conf import settings
from dashboard.models import *
from django.core.files.storage import FileSystemStorage
from django.http import HttpResponse
from django.template.loader import render_to_string
# from weasyprint import HTML
from django.templatetags.static import static
import base64

from django.core.mail import EmailMultiAlternatives



# def sendquotation(request,id):
#     print(id)
#     quo = Quotation.objects.get(id=id)
#     image1 = os.path.join(BASE_DIR, 'static') +'img/quotation/main_logo.png'
#     html_string = render_to_string('sendquotation.html', {'quo': quo, 'image1': image1})
#     print("HIII ashu")
#     # html = HTML(string=html_string)
#     html = HTML(string=html_string, base_url=request.build_absolute_uri())
#     abc1 = static('css/css.css')
#     loc = settings.MEDIA_ROOT
#     loc2 = loc + '/tmp/mypdf' + str(quo.id) + '.pdf'
#     html.write_pdf(target=loc2,stylesheets=['https://fonts.googleapis.com/css?family=Poppins:300,400,500,600,700', 'http://127.0.0.1:8000/static/css/css.css']);
#
#
#     quot = Quotation.objects.create(csv_file=loc2)
#     # FileUpload.objects.create(csv_file=loc2)
#     # fs = FileSystemStorage(loc)
#     # with fs.open(loc2) as pdf:
#     #
#     #     response = HttpResponse(pdf, content_type='application/pdf')
#     #     response['Content-Disposition'] = 'attachment; filename="mypdf.pdf"'
#     #     print(dir(response))
#     #     return response
#
#     # return response
#     print("Hi")
#     quo = Quotation.objects.get(id=id)
#     acc = Account.objects.get(company_name=quo.account).email
#     print("Emailefsfafafa",acc)
#
#     context={
#     'quo':quo,
#
#     }
#
#     print(quo)
#
#     # message = Mail(
#     # from_email='info@souvenirpublisher.in',
#     # to_emails='vasu@dreambox.cloud',
#     # subject='Test Mail',
#     # html_content='<strong>and easy to do anywhere, even with Python</strong>')
#     # file_path = quot.csv_file.path
#     # with open(file_path, 'rb') as f:
#     #     data = f.read()
#     #     f.close()
#     # encoded = base64.b64encode(data).decode()
#     # attachment = Attachment()
#     # attachment.file_content = FileContent(encoded)
#     # attachment.file_type = FileType('application/pdf')
#     # attachment.file_name = FileName('Quotation')
#     # attachment.disposition = Disposition('attachment')
#     # # attachment.add_attachment(file_= abcd, name="sendqut.pdf")
#     # attachment.content_id = ContentId(file_path)
#     # message.attachment = quot.csv_file.path
#     #     # message.add_substitution('-name-',name)
#     # try:
#     #     sendgrid_client = sendgrid.SendGridAPIClient(api_key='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')
#     #     response = sendgrid_client.send(message)
#     #     print(response.status_code)
#     #     print(response.body)
#     #     print(response.headers)
#     # except Exception as e:
#     #     pass
#     #         # print(e.message)
#
#     from django.core.mail import EmailMultiAlternatives
#     kwargs = dict(
#     to=['shahirahul26@gmail.com'],
#     from_email='info@souvenirpublisher.in',
#     subject="New Test Mail",
#     body='Sample Email for you to test attachment.',
#     )
#     message = EmailMultiAlternatives(**kwargs)
#     abc1 = static('dream-box.png')
#     message.attach_file(quot.csv_file.path)
#     message.send()
#
#
#
#
#     # template = get_template('sendquotation.html')
#     # pdf = render_to_pdf('sendquotation.html', context)
#     # print(pdf)
#     # if pdf:
#     #             purch_id = new_purchase.pk
#     #             response = HttpResponse(pdf, content_type='application/pdf')
#     #             filename = 'purchase_%s.pdf' % (purch_id)
#     #             download = request.GET.get('download')
#     #             content = "attachment; filename=%s " % (filename)
#     #             response['Content-Disposition'] = content
#     #             receipt_file = BytesIO(pdf.content)
#     #             purch_upd = purchase.objects.get(pk=purch_id)
#     #             purch_upd.receipt = File(receipt_file, filename)
#     #             purch_upd.save()
#     return render(request,"sendquotation.html",context)

def sendquotation(request,id):
    quo = Quotation.objects.get(id=id)


    context={
    'quo':quo,

    }
    return render(request,"sendquotation.html",context)


def sendquotation1(request,id):
    quo = Quotation.objects.get(id=id)


    context={
    'quo':quo,

    }
    return render(request,"sendquotation1.html",context)





@login_required
def pushquotationtoworkorder(request,id):
        # status = STATUS_CHOICE
        print("id", id)
        priority = PRIORITY_CHOICE
        contact = Contact.objects.all()
        account = Account.objects.all()
        assigned_to = Teams.objects.all()
        quotation = Quotation.objects.all()
        instrument = instrumentMaster.objects.all()
        quotation = Quotation.objects.get(id=id)
        form2 = QuotationForm(instance=quotation)
        # try:
        #     user = Quotation.objects.get(id=id)
        # except Quotation.DoesNotExist:
        #     user = None
        # print(user)
        woToPush = workingorder(account=quotation.account, contact=quotation.contact)

        mainRahul = quotation.id
        # iNeed = QuotationItem()
        iCan = []
        for item in quotation.quotationItem.all():

            iCan.append(woItem(itemName=item.itemName, qty=item.qty, unit_price=item.unit_price))
            # woToPush.wo_item.add(iNeed)
        form = workingorderForm(instance=woToPush)
        print("what is icon", iCan)
        # print(working.instrument.all())
        # jobs = JobItems.objects.all()
        work_id = []
        ints = UUCMaster.objects.all()
        working = woToPush
        # ids    = work_id.values_list('pk', flat=True)
        # woItem.objects.values('id').
        # print("1st check", working.assigned_to)
        data = {'account': quotation.account,}
        # form = workingorderForm(initial=data)
        form1 = woItemForm()
        if request.method == "POST":

            # company_name = request.POST.get('company_name')
            contact_name = request.POST.get('contact_name')
            opportunity = request.POST.get('opportunity')
            enquiry = request.POST.get('enquiry')
            contact = request.POST.get('contact')
            working_status = request.POST.get('working_status')
            print("check working status", working_status)

            # print("Hi")
            account = request.POST.get('account')
            priorities = request.POST.get('priorities')
            print("check priprties", priorities)


            assigned_to = request.POST.get('assigned_to')
            assigned_on = request.POST.get('assigned_on')
            print("check assigned to", assigned_to)

            qut = request.POST.get('ref_no')
            qut_id = Quotation.objects.get(ref_no=qut).id
            # print("check quation",quotation)
            # instruments = request.POST.getlist('instrument')
            # work_file = request.FILES.get('work_file')
            allvalue = request.POST.get('arrayOID[]')


            allvalue = json.loads(allvalue)
            print("testa all value",allvalue )
            # print(instruments)
            # works = workingorder.objects.get(id=id)
            # working.company_name=company_name
            working.contact_name=contact_name
            working.assigned_on=assigned_on
            qoute = Quotation.objects.get(id=qut_id)
            qoute.is_converted = True
            qoute.save()
            # working.working_status = working_status
            working.priorities=priorities
            working.quotation = Quotation.objects.get(id=qut_id)
            working.priorities = priorities
            working.working_status = working_status
            working.created_by=request.user
            try:
                working.contact = Contact.objects.get(id= contact)
            except:
                pass
            working.save()

            try:
                working.account = Account.objects.get(id= account)
            except:
                pass
                # raise
            if assigned_to:
                abcd = User.objects.get(id= assigned_to)

                working.assigned_to.add(abcd)
                working.save()

            # working.quotation = Quotation.objects.get(id= quotation)

            working.save()

            # working.wo_item.all().delete()
            for item in  allvalue:
                    instr = woItem.objects.create(itemName=UUCMaster.objects.get(id=item['itemName']))
                    instr.qty = item['qty']
                    instr.unit_price = item['unit_price']

                    instr.save()
                    working.wo_item.add(instr)
                    working.save()

            working.save()
        print(iCan)

        # print(working.assigned_to.all())
        context={
            'form':form,
            'form1': form1,
            'form2':form2,
            # 'status':status,
            'priority':priority,
            'contact':contact,
            'account':account,
            'assigned_to':assigned_to,
            'quotation':quotation,
            'instrument':instrument,
            'working':working,
            'work_id': work_id,
            'woToPush':woToPush,
            'mainRahul': mainRahul,

            'ints': ints,
            # 'iNeed': iNeed,
            'iCan': iCan
        }
        return render(request,"quotation/pushquotationtoworkorder.html",context)

def getContact(request):
    countryId = request.GET.get('countryId')
    print(countryId)
    cities = Account.objects.get(id=countryId).calibration_address.all()
    print(">>>>>", cities)

    return render(request,"quotation/drop.html",{'cities': cities})

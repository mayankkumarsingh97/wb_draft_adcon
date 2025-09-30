from django.db import models
from uuc.models import *
from accounts.models import *
from contacts.models import Contact
from user.models import User
from common.utils import *
# Create your models here.
from num2words import num2words
import datetime
class woItem(models.Model):
    # s_no = models.CharField(verbose_name="Serial No.", blank=True, null=True, max_length=255)
    itemName = models.ForeignKey("uuc.UUCMaster", verbose_name="UUC Name", blank=True, null=True,on_delete=models.CASCADE)
    qty = models.CharField(verbose_name="Quantity", default=0, blank=True, null=True, max_length=255)
    unit_price = models.CharField(verbose_name="Price", default=0, blank=True, null=True, max_length=255)
    is_approved = models.BooleanField(default=False,verbose_name="Is Approved",blank=True)
    is_rejected = models.BooleanField(default=False,verbose_name="Is Rejected",blank=True)

    def __str__(self):
        abc = self.itemName.instrument_name
        abd = self.qty
        abe = abc + ' * ' + str(abd)
        return abe

    def get_total(self):
        total = int(self.qty) * float(self.unit_price)
        gst= total*0.18
        tgst=total +gst

        return total
        # return gst
    def get_total_val(self):
        total = int(self.qty) * int(self.unit_price)

        return total

    def gst(self):
        total = int(self.qty) * float(self.unit_price)
        gst= total*0.18
        return gst

    def grand_total(self):
        total = int(self.qty) * float(self.unit_price)
        gst= total*0.18
        tgst = total + gst
        # tgst = num2words(tgst)

        return tgst
    def num_total(self):
        total = int(self.qty) * float(self.unit_price)
        gst= total*0.18
        tgst = total + gst
        tgst = num2words(tgst)

        return tgst



    # def __str__(self):
    #     return self.s_no


class workingorder(models.Model):
# company_name
    # company_name = models.ForeignKey("home.Account",related_name="wo_acc",verbose_name="COmpany", blank=True, null=True, on_delete=models.SET_NULL)
    working_status = models.CharField(max_length=200,blank=True,null=True,choices=STATUS_CHOICE,verbose_name="Working Status")
    location = models.CharField(max_length=200,blank=True,null=True,choices=SITE_CHOICE,verbose_name="Job Location")
    quotation = models.ForeignKey("quotation.Quotation",related_name="quotation_wo",verbose_name="Quotation", blank=True, null=True, on_delete=models.SET_NULL)
    discount = models.IntegerField(verbose_name="discount", default=0, blank=True, null=True)
    job = models.ForeignKey("job.Jobs",related_name="wo_job",verbose_name="Job", blank=True, null=True, on_delete=models.SET_NULL)
    priorities = models.CharField(max_length=200,blank=True,null=True,choices=PRIORITY_CHOICE,verbose_name="Priority Status")
    contact = models.ForeignKey("contacts.Contact",related_name="Working_contact",verbose_name="Contact", blank=True, null=True, on_delete=models.SET_NULL)
    account = models.ForeignKey("accounts.Account",related_name="Working_account",verbose_name="Account", blank=True, null=True, on_delete=models.SET_NULL)
    qoutation_app = models.BooleanField(default=False,blank=True)
    assigned_to = models.ManyToManyField("user.User", verbose_name="Work assigned to",related_name="work_assigned_to",blank=True)
    assigned_on = models.CharField(max_length=200,blank=True,null=True,choices=SITE_CHOICE,verbose_name=" Workedorder Assigned On")
    contact_name = models.CharField(
        pgettext_lazy("Name of Contact", "Contact Name"), max_length=120, null=True
    )
    wo_item = models.ManyToManyField("workorder.woItem",verbose_name="Instruments",related_name="woItemWo",blank=True)
    workfile = models.FileField(upload_to="WorkFile", blank=True, null=True)
    created_by = models.ForeignKey("user.User", related_name="workorder_created_by", on_delete=models.SET_NULL, blank=True, null=True)
    created_on = models.DateTimeField(verbose_name="Created on", blank=True, null=True, default=datetime.date.today())
    is_srf = models.BooleanField(default=False)
    def __str__(self):
        abc = str(self.account)
        # + ' - ' + str(self.get_total())
        return abc

    def get_total(self):
        rNeed = 0
        for item in self.wo_item.all():
            rNeed += item.get_total()

        return rNeed

    def subtoalsum(self):
        quotationitem = self.wo_item.all()
        amt = 0
        for item in quotationitem:
            amt += item.get_total_val()
        # amt = sum([item.get_total for item in quotationitem])
        # amt =  quotationitem.first().get_total()
        return amt


    def totaldis(self):
        dis = self.discount
        amt = self.subtoalsum() * int(dis) / 100
        # amt = sum([item.get_total for item in quotationitem])
        # amt =  quotationitem.first().get_total()
        return amt

    def totalsum(self):
        # dis
        amt = self.subtoalsum() - self.totaldis()
        # amt = 0
        # for item in quotationitem:
        #     amt += item.discount()
        # amt = sum([item.get_total for item in quotationitem])
        # amt =  quotationitem.first().get_total()
        return amt

    def gst(self):
        gstamt = self.totalsum() * 0.18

        g = round(gstamt, 2)
        # amt = 0
        # for item in quotationitem:
        #     amt += item.discount()
        # amt = sum([item.get_total for item in quotationitem])
        # amt =  quotationitem.first().get_total()
        return g

    def grandtotal(self):
        grandamt = self.gst() + self.subtoalsum()

        gross = round(grandamt, 2)

        # amt = 0
        # for item in quotationitem:
        #     amt += item.discount()
        # amt = sum([item.get_total for item in quotationitem])
        # amt =  quotationitem.first().get_total()
        return gross

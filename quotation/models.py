from django.db import models

# Create your models here.
import arrow
from django.db import models
from django.utils.translation import pgettext_lazy
from django.utils.translation import ugettext_lazy as _
from phonenumber_field.modelfields import PhoneNumberField

from accounts.models import Account, Tags
from contacts.models import Contact
from common.models import User
from common.utils import COUNTRIES, LEAD_SOURCE, LEAD_STATUS, return_complete_address
from common.utils import STAGES, SOURCES, CURRENCY_CODES,Quotation_Status
from teams.models import Teams
from django.utils import timezone
# Create your models here.


class QuotationItem(models.Model):
    s_no = models.CharField(verbose_name="Serial No.", blank=True, null=True, max_length=255)
    itemName = models.ForeignKey("uuc.UUCMaster", verbose_name="Item Name", blank=True, null=True,on_delete=models.CASCADE)
    qty = models.CharField(verbose_name="Quantity", default=0, blank=True, null=True, max_length=255)
    unit_price = models.CharField(verbose_name="Price", default=0, blank=True, null=True, max_length=255)
    is_approved = models.BooleanField(default=False,verbose_name="Is Approved",blank=True)
    is_rejected = models.BooleanField(default=False,verbose_name="Is Rejected",blank=True)


    def get_total(self):
        total = int(self.qty) * int(self.unit_price)

        return total







    def __str__(self):
        return str(self.s_no)





class Quotation(models.Model):
    ref_no = models.CharField(verbose_name="Refrence number", blank=True, null=True, max_length=255)
    opportunity = models.ForeignKey("opportunity.opportunity", blank=True, null=True, related_name="Quotation_opportunity", on_delete=models.SET_NULL)
    contact_name = models.CharField(
        pgettext_lazy("Name of Contact", "Contact Name"), max_length=120, null=True
    )
    contact = models.ForeignKey("contacts.Contact",related_name="Quotation_contact",verbose_name="Contact", blank=True, null=True, on_delete=models.SET_NULL)
    enquiry = models.ForeignKey("enquiry.Enquiry",related_name="enquiry_quotation",verbose_name="Enquiry", blank=True, null=True, on_delete=models.SET_NULL)
    discount = models.IntegerField(verbose_name="discount", default=0, blank=True, null=True)
    conveyance = models.IntegerField(verbose_name="conveyance", default=0, blank=True, null=True)
    account = models.ForeignKey("accounts.Account",related_name="Quotation_account",verbose_name="Address", blank=True, null=True, on_delete=models.SET_NULL)
    work_date = models.DateField(blank=True, null=True)
    quotationItem = models.ManyToManyField(QuotationItem, related_name="quotation_jobitems", blank=True)
    calibration_address = models.CharField(verbose_name="Calibration Address", blank=True, null=True, max_length=255)
    # contact = models.ForeignKey(Contact, related_name="quotation_contact", blank=True, null=True, on_delete=models.SET_NULL)
    comment = models.TextField(blank=True,null=True)
    is_active = models.BooleanField(default=False,verbose_name="Is Active",blank=True)
    ready_for_approval = models.BooleanField(default=False,verbose_name="Ready for Approval",blank=True)
    is_approved = models.BooleanField(default=False,verbose_name="Is Approved",blank=True)
    is_approved_by_owner = models.BooleanField(default=False,verbose_name="Is Approved by Owner",blank=True)
    is_rejected = models.BooleanField(default=False,verbose_name="Is Rejected",blank=True)
    is_rejected_by_customer = models.BooleanField(default=False,verbose_name="Is Rejected by Owner",blank=True)
    is_sent = models.BooleanField(default=False,verbose_name="Is mail sent",blank=True)
    created_by = models.ForeignKey("user.User", related_name="quotation_created_by", on_delete=models.SET_NULL, blank=True, null=True)
    is_converted = models.BooleanField(default=False,verbose_name="Is Converted in Workorder")
    # created_on = models.DateTimeField(verbose_name="Quotation Created on", blank=True, null=True)
    remarks = models.TextField(max_length=600, null=True)
    created_on = models.DateTimeField(verbose_name="Quotation Created on", default=timezone.now)
    quotation_status = models.CharField(max_length=200,blank=True,null=True,choices=Quotation_Status,verbose_name="Quotation Status ")

    def __str__(self):
        return str(self.ref_no)



    def subtoalsum(self):
        quotationitem = self.quotationItem.all()
        amt = 0
        for item in quotationitem:
            amt += item.get_total()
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

        amt = self.subtoalsum() - self.totaldis() + self.totalconveyance()
        # amt = 0
        # for item in quotationitem:
        #     amt += item.discount()
        # amt = sum([item.get_total for item in quotationitem])
        # amt =  quotationitem.first().get_total()
        return amt

    def totalconveyance(self):
        con = self.conveyance
        amt = self.subtoalsum() + int(con)
        # amt = 0
        # for item in quotationitem:
        #     amt += item.discount()
        # amt = sum([item.get_total for item in quotationitem])
        # amt =  quotationitem.first().get_total()
        return con

    def gst(self):
        gstamt = self.totalsum() * 0.18

        g = round(gstamt, 3)
        # amt = 0
        # for item in quotationitem:
        #     amt += item.discount()
        # amt = sum([item.get_total for item in quotationitem])
        # amt =  quotationitem.first().get_total()
        return g

    def grandtotal(self):
        grandamt = self.gst() + self.subtoalsum()

        # amt = 0
        # for item in quotationitem:
        #     amt += item.discount()
        # amt = sum([item.get_total for item in quotationitem])
        # amt =  quotationitem.first().get_total()
        return grandamt

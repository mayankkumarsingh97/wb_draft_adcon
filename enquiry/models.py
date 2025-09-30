from django.db import models
import datetime
# Create your models here.
from phonenumber_field.modelfields import PhoneNumberField

from django.utils.translation import ugettext_lazy as _
from common.utils import *
from django.utils.text import slugify
import datetime
from num2words import num2words
from contacts.models import *
from opportunity.models import *
from leads.models import *
from accounts.models import *
from quotation.models import *
from user.models import *
# Create your models here.




class EnquiryItem(models.Model):
    s_no = models.CharField(verbose_name="Serial No.", blank=True, null=True, max_length=255)
    itemName = models.ForeignKey("uuc.UUCMaster", verbose_name="Item Name", blank=True, null=True,on_delete=models.CASCADE)
    qty = models.CharField(verbose_name="Quantity", default=0, blank=True, null=True, max_length=255)
    unit_price = models.CharField(verbose_name="Price", default=0, blank=True, null=True, max_length=255)
    is_approved = models.BooleanField(default=False,verbose_name="Is Approved",blank=True)
    is_rejected = models.BooleanField(default=False,verbose_name="Is Rejected",blank=True)

    def get_total():
        total = int(self.qty) * float(self.unit_price)
        return total

    def __str__(self):
        return str(self.s_no)


class Enquiry(models.Model):
    name = models.CharField(verbose_name="Name",null=True, blank=True, max_length=64)
    company_name = models.CharField(verbose_name="Company Name",null=True, blank=True, max_length=64)
    email = models.EmailField(null=True, blank=True)
    phone = PhoneNumberField(null=True, blank=True)
    address_line = models.CharField(_("Address"), max_length=255, blank=True, null=True)
    street = models.CharField(_("Street"), max_length=55, blank=True, null=True)
    city = models.CharField(_("City"), max_length=255, blank=True, null=True)
    state = models.CharField(_("State"), max_length=255, blank=True, null=True)
    postcode = models.CharField(
        _("Post/Zip-code"), max_length=64, blank=True, null=True
    )
    enquiryItem = models.ManyToManyField(EnquiryItem, related_name="enquiry_jobitems", blank=True)
    country = models.CharField(max_length=3, choices=COUNTRIES, blank=True, null=True)
    LeadDetails = models.ForeignKey("leads.Lead",on_delete=models.SET_NULL,verbose_name="Lead Details",related_name="EnquiryLead",null=True,blank=True)
    oppDetails = models.ForeignKey("opportunity.Opportunity",on_delete=models.SET_NULL,verbose_name="Opportunity Details",related_name="EnquiryOppi",null=True,blank=True)
    AccountDetails = models.ForeignKey("accounts.Account",on_delete=models.SET_NULL,verbose_name="Account Details",related_name="EnquiryAcc",null=True,blank=True)
    is_active = models.BooleanField(default=False,verbose_name="Is Active",blank=True)
    created_by = models.ForeignKey("user.User", related_name="Enq_created_by", on_delete=models.SET_NULL, null=True,blank=True)
    created_on = models.DateTimeField(verbose_name="Created on", auto_now_add=True,blank=True)
    meta = models.CharField(max_length=100000,default=None,null=True,blank=True)
    slug = models.SlugField(max_length=500, blank=True, null=True)

    def get_slug(self):
        if self.LeadDetails:
            slug = self.LeadDetails.first_name.replace(',','-') + "-"
            slug += self.LeadDetails.last_name.replace(',','-')
        elif self.oppDetails:
            slug = self.oppDetails.name.replace(',','-')
        elif self.AccountDetails:
            slug = self.AccountDetails.company_name.replace(',','-')
        else:
            slug = self.company_name.replace(',','-')

        return slugify(slug)

    def save(self, *args, **kwargs):
        if self.LeadDetails:
            meta_save = self.LeadDetails.first_name.replace(',',' ') + " "
            meta_save += self.LeadDetails.last_name.replace(',',' ')
        elif self.oppDetails:
            meta_save = self.oppDetails.name.replace(',',' ')
        elif self.AccountDetails:
            meta_save = self.AccountDetails.company_name.replace(',',' ')
        else:
            meta_save = self.company_name.replace(',','-')
        self.meta = meta_save
        self.slug = self.get_slug()
        super(Enquiry, self).save(*args, **kwargs)



    def __str__(self):
        if self.LeadDetails:
            return( f'{self.LeadDetails}')
        elif self.oppDetails:
            return (f'{self.oppDetails}')
        elif self.AccountDetails:
            return(f'{self.AccountDetails}')
        else:
            return (f'{self.name}')

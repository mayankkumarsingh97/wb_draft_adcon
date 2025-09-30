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
from observation.models import *

# # Create your models here.
# class User(AbstractBaseUser, PermissionsMixin):
#     Choice = (
#       ('Admin', 'Admin'),
#       ('Owner', 'Owner'),
#       ('HR', 'HR'),
#       ('Manager', 'Manager'),
#       ('TeamLead', 'TeamLead'),
#       ('Executive', 'Executive'),
#   )
#     file_prepend = "users/profile_pics"
#     username = models.CharField(max_length=100, unique=True)
#     first_name = models.CharField(max_length=150, blank=True)
#     last_name = models.CharField(max_length=150, blank=True)
#     email = models.EmailField(max_length=255, unique=True)
#     empcode = models.CharField(max_length=100, null=True)
#     designation = models.CharField(max_length=100, null=True)
#     is_active = models.BooleanField(default=True)
#     is_admin = models.BooleanField(default=False)
#     is_staff = models.BooleanField(default=False)
#     date_joined = models.DateTimeField(("date joined"), auto_now_add=True)
#     role = models.CharField(max_length=50, choices=ROLES)
#     profile_pic = models.FileField(
#         max_length=1000, upload_to='img_url', null=True, blank=True
#     )
#     has_sales_access = models.BooleanField(default=False)
#     has_marketing_access = models.BooleanField(default=False)
#
#     USERNAME_FIELD = "email"
#     REQUIRED_FIELDS = [
#         "username",
#     ]
#
#     objects = UserManager()
#
#     def get_short_name(self):
#         return self.username
#
#     def documents(self):
#         return self.document_uploaded.all()
#
#     def get_full_name(self):
#         full_name = None
#         if self.first_name or self.last_name:
#             full_name = self.first_name + " " + self.last_name
#         elif self.username:
#             full_name = self.username
#         else:
#             full_name = self.email
#         return full_name
#
#     @property
#     def created_on_arrow(self):
#         return arrow.get(self.date_joined).humanize()
#
#     class Meta:
#         ordering = ["-is_active"]
#
#     def __str__(self):
#         return self.email
#
# class AddressItems(models.Model):
#     calibration_address = models.CharField(
#         _("Address"), max_length=255, blank=True, default=""
#     )
#     calibration_address_street = models.CharField(_("Street"), max_length=55, blank=True, default="")
#     calibration_address_city = models.CharField(_("City"), max_length=255, blank=True, default="")
#     calibration_address_state = models.CharField(_("State"), max_length=255, blank=True, default="")
#     calibration_address_postcode = models.CharField(
#         _("Post/Zip-code"), max_length=64, blank=True, default=""
#     )
#     calibration_address_country = models.CharField(max_length=3, choices=COUNTRIES, blank=True, null=True)
#
#     billing_address_line = models.CharField(
#         _("Address"), max_length=255, blank=True, null=True
#     )
#     billing_street = models.CharField(_("Street"), max_length=55, blank=True, null=True)
#     billing_city = models.CharField(_("City"), max_length=255, blank=True, null=True)
#     billing_state = models.CharField(_("State"), max_length=255, blank=True, null=True)
#     billing_postcode = models.CharField(
#         _("Post/Zip-code"), max_length=64, blank=True, null=True
#     )
#     billing_country = models.CharField(
#         max_length=3, choices=COUNTRIES, blank=True, null=True
#     )
#
#     def __str__(self):
#         return self.calibration_address

class Address(models.Model):
    shipping_address = models.CharField(
        _("Address"), max_length=255, blank=True, default="",null=True
    )
    shipping_street = models.CharField(_("Street"), max_length=55, blank=True, default="")
    shipping_city = models.CharField(_("City"), max_length=255, blank=True, default="")
    shipping_state = models.CharField(_("State"), max_length=255, blank=True, default="")
    shipping_postcode = models.CharField(
        _("Post/Zip-code"), max_length=64, blank=True, default=""
    )
    shipping_country = models.CharField(max_length=3, choices=COUNTRIES, blank=True, null=True)

    address_line =models.CharField( max_length=255, blank=True, null=True,verbose_name="Calbration Address")
    street = models.CharField(_("Street"), max_length=55, blank=True, default="")
    city = models.CharField(_("City"), max_length=255, blank=True, default="")
    state = models.CharField(_("State"), max_length=255, blank=True, default="")
    postcode = models.CharField(
        _("Post/Zip-code"), max_length=64, blank=True, default=""
    )
    country = models.CharField(max_length=3, choices=COUNTRIES, blank=True, null=True)

    def __str__(self):
        return self.shipping_address if self.shipping_address else ""

    def get_complete_address(self):
        address = ""
        if self.address_line:
            address += self.address_line
        if self.street:
            if address:
                address += ", " + self.street
            else:
                address += self.street
        if self.city:
            if address:
                address += ", " + self.city
            else:
                address += self.city
        if self.state:
            if address:
                address += ", " + self.shipping_state
            else:
                address += self.state
        if self.postcode:
            if address:
                address += ", " + self.postcode
            else:
                address += self.postcode
        if self.country:
            if address:
                address += ", " + self.get_country_display()
            else:
                address += self.get_country_display()
        return address





# class Comment(models.Model):
#     case = models.ForeignKey(
#         "cases.Case",
#         blank=True,
#         null=True,
#         related_name="cases",
#         on_delete=models.CASCADE,
#     )
#     comment = models.CharField(max_length=255)
#     commented_on = models.DateTimeField(auto_now_add=True)
#     commented_by = models.ForeignKey(
#         User, on_delete=models.CASCADE, blank=True, null=True
#     )
#     account = models.ForeignKey(
#         "accounts.Account",
#         blank=True,
#         null=True,
#         related_name="accounts_comments",
#         on_delete=models.CASCADE,
#     )
#     lead = models.ForeignKey(
#         "leads.Lead",
#         blank=True,
#         null=True,
#         related_name="leads_comments",
#         on_delete=models.CASCADE,
#     )
#     opportunity = models.ForeignKey(
#         "opportunity.Opportunity",
#         blank=True,
#         null=True,
#         related_name="opportunity_comments",
#         on_delete=models.CASCADE,
#     )
#     contact = models.ForeignKey(
#         "contacts.Contact",
#         blank=True,
#         null=True,
#         related_name="contact_comments",
#         on_delete=models.CASCADE,
#     )
#     user = models.ForeignKey(
#         "User",
#         blank=True,
#         null=True,
#         related_name="user_comments",
#         on_delete=models.CASCADE,
#     )
#
#     task = models.ForeignKey(
#         "tasks.Task",
#         blank=True,
#         null=True,
#         related_name="tasks_comments",
#         on_delete=models.CASCADE,
#     )
#
#     invoice = models.ForeignKey(
#         "invoices.Invoice",
#         blank=True,
#         null=True,
#         related_name="invoice_comments",
#         on_delete=models.CASCADE,
#     )
#
#     event = models.ForeignKey(
#         "events.Event",
#         blank=True,
#         null=True,
#         related_name="events_comments",
#         on_delete=models.CASCADE,
#     )
#
#     def get_files(self):
#         return Comment_Files.objects.filter(comment_id=self)
#
#     @property
#     def commented_on_arrow(self):
#         return arrow.get(self.commented_on).humanize()

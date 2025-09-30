import arrow
from django.db import models
from django.utils.translation import pgettext_lazy
from django.utils.translation import ugettext_lazy as _

from common.models import User,Address
from common.utils import INDCHOICES, COUNTRIES
from phonenumber_field.modelfields import PhoneNumberField
from django.utils.text import slugify
from contacts.models import Contact
from teams.models import Teams
from common import utils


class Tags(models.Model):
    name = models.CharField(max_length=20)
    slug = models.CharField(max_length=20, unique=True, blank=True)

    def save(self, *args, **kwargs):
        self.slug = slugify(self.name)
        super(Tags, self).save(*args, **kwargs)


class Account(models.Model):
    company_name = models.CharField(pgettext_lazy("Name of Account", "Comapany Name"), max_length=64,blank=True, null=True)
    email = models.EmailField()
    phone = PhoneNumberField(null=True)
    industry = models.CharField(
        _("Industry Type"), max_length=255, choices=INDCHOICES, blank=True, null=True
    )
    parent = models.ForeignKey('self', null=True, on_delete=models.CASCADE, blank=True,related_name="parent_acc",verbose_name="Master customer")
    # billing_address = models.ForeignKey(
    #     Address, related_name='account_billing_address', on_delete=models.CASCADE, blank=True, null=True)
    calibration_address = models.ManyToManyField(Address, max_length=255, blank=True, null=True,verbose_name="Calbration Address")
    billing_address_line = models.CharField(
        _("Address"), max_length=255, blank=True, null=True
    )
    billing_street = models.CharField(_("Street"), max_length=55, blank=True, null=True)
    billing_city = models.CharField(_("City"), max_length=255, blank=True, null=True)
    billing_state = models.CharField(_("State"), max_length=255, blank=True, null=True)
    billing_postcode = models.CharField(
        _("Post/Zip-code"), max_length=64, blank=True, null=True
    )
    billing_country = models.CharField(
        max_length=3, choices=COUNTRIES, blank=True, null=True
    )
    company_logo = models.ImageField(upload_to='logos', blank=True)
    gstin =models.CharField(_("GSTIN"), max_length=255, blank=True, null=True)
    pan_no =models.CharField(_("PAN_No"), max_length=255, blank=True, null=True)
    department =models.CharField(_("Department"), max_length=255, blank=True, null=True)
    contact_ref =models.CharField(_("contact_ref"), max_length=255, blank=True, null=True)
    invoice_No =models.IntegerField(_("invoice_No"),blank=True, null=True)
    date = models.DateTimeField(auto_now_add=True,  null=True, blank=True)
    place =models.CharField(_("Place"), max_length=255, blank=True, null=True)
    reverse_charge =models.CharField(_("Reverse Charge"), max_length=255, blank=True, null=True)
    payment_terms =models.CharField(_("Payment Terms"), max_length=255, blank=True, null=True)
    order_no =models.CharField(_("Order No"), max_length=255, blank=True, null=True)
    order_date =models.CharField(_("Order Date"), max_length=255, blank=True, null=True)
    challan_no =models.CharField(_("Challan No"), max_length=255, blank=True, null=True)

    # challan_date =models.DateTimeField(auto_now_add=True,  null=True, blank=True)
    supplier_ref_no=models.CharField(_("supplier_ref_no"), max_length=255, blank=True, null=True)
    other_reference=models.CharField(_("other_reference "), max_length=255, blank=True, null=True)
    website = models.URLField(_("Website"), blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    created_by = models.ForeignKey(
        User, related_name="account_created_by", on_delete=models.SET_NULL, null=True
    )
    created_on = models.DateTimeField(_("Created on"), auto_now_add=True)
    is_active = models.BooleanField(default=False)
    tags = models.ManyToManyField(Tags, blank=True)
    status = models.CharField(
        choices=utils.ACCOUNT_STATUS_CHOICE, max_length=64, default="open", null=True
    )
    lead = models.ForeignKey(
        "leads.Lead", related_name="account_leads", on_delete=models.SET_NULL, null=True
    )
    contact_name = models.CharField(
        pgettext_lazy("Name of Contact", "Contact Name"), max_length=120
    )
    contacts = models.ManyToManyField(
        "contacts.Contact", related_name="account_contacts"
    )
    assigned_to = models.ManyToManyField(User, related_name="account_assigned_users")
    teams = models.ManyToManyField(Teams, related_name="account_teams")

    class Meta:
        ordering = ["-created_on"]

    def __str__(self):
         return str(self.company_name) + "  "+"  "+ str(self.billing_street)

    def get_complete_address(self):
        """Concatenates complete address."""
        address = ""
        add_to_address = [
            self.billing_street,
            self.billing_city,
            self.billing_state,
            self.billing_postcode,
            self.get_billing_country_display(),
        ]
        address = utils.append_str_to(address, *add_to_address)

        return address

    @property
    def created_on_arrow(self):
        return arrow.get(self.created_on).humanize()

    @property
    def contact_values(self):
        contacts = list(self.contacts.values_list("id", flat=True))
        return ",".join(str(contact) for contact in contacts)

    @property
    def get_team_users(self):
        team_user_ids = list(self.teams.values_list("users__id", flat=True))
        return User.objects.filter(id__in=team_user_ids)

    @property
    def get_team_and_assigned_users(self):
        team_user_ids = list(self.teams.values_list("users__id", flat=True))
        assigned_user_ids = list(self.assigned_to.values_list("id", flat=True))
        user_ids = team_user_ids + assigned_user_ids
        return User.objects.filter(id__in=user_ids)

    @property
    def get_assigned_users_not_in_teams(self):
        team_user_ids = list(self.teams.values_list("users__id", flat=True))
        assigned_user_ids = list(self.assigned_to.values_list("id", flat=True))
        user_ids = set(assigned_user_ids) - set(team_user_ids)
        return User.objects.filter(id__in=list(user_ids))


class Email(models.Model):
    from_account = models.ForeignKey(
        Account, related_name="sent_email", on_delete=models.SET_NULL, null=True
    )
    recipients = models.ManyToManyField(Contact, related_name="recieved_email")
    message_subject = models.TextField(null=True)
    message_body = models.TextField(null=True)
    timezone = models.CharField(max_length=100, default="UTC")
    scheduled_date_time = models.DateTimeField(null=True)
    scheduled_later = models.BooleanField(default=False)
    created_on = models.DateTimeField(auto_now_add=True)
    from_email = models.EmailField()
    rendered_message_body = models.TextField(null=True)

    def __str__(self):
        return self.message_subject


class EmailLog(models.Model):
    """ this model is used to track if the email is sent or not """

    email = models.ForeignKey(
        Email, related_name="email_log", on_delete=models.SET_NULL, null=True
    )
    contact = models.ForeignKey(
        Contact, related_name="contact_email_log", on_delete=models.SET_NULL, null=True
    )
    is_sent = models.BooleanField(default=False)

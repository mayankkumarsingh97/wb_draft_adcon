from django.db import models

# Create your models here.
import arrow
from django.db import models
from django.utils.translation import pgettext_lazy
from django.utils.translation import ugettext_lazy as _
from phonenumber_field.modelfields import PhoneNumberField
from django.utils import timezone

from contacts.models import Contact
from common.models import User
from common.utils import COUNTRIES, LEAD_SOURCE, LEAD_STATUS, return_complete_address
from common.utils import STAGES, SOURCES, CURRENCY_CODES
from teams.models import Teams


class Opportunity(models.Model):
    company_name = models.CharField(_("Company name"), null=True, max_length=255)
    email = models.EmailField(null=True, blank=True)
    lead = models.ForeignKey(
        "leads.Lead",
        related_name="leads_opp",
        on_delete=models.CASCADE,
        blank=True,
        null=True,
    )
    phone = PhoneNumberField(null=True, blank=True)
    status = models.CharField(
        _("Status of Lead"), max_length=255, blank=True, null=True,default=None, choices=LEAD_STATUS
    )
    source = models.CharField(
        _("Source of Lead"), max_length=255, blank=True, null=True
    )
    address_line = models.CharField(_("Address"), max_length=255, blank=True, null=True)
    street = models.CharField(_("Street"), max_length=55, blank=True, null=True)
    city = models.CharField(_("City"), max_length=255, blank=True, null=True)
    state = models.CharField(_("State"), max_length=255, blank=True, null=True)
    postcode = models.CharField(
        _("Post/Zip-code"), max_length=64, blank=True, null=True
    )
    country = models.CharField(max_length=3, choices=COUNTRIES, blank=True, null=True)
    account = models.ForeignKey(
        "accounts.Account",
        related_name="opportunities",
        on_delete=models.CASCADE,
        blank=True,
        null=True,
    )
    stage = models.CharField(
        pgettext_lazy("Stage of Opportunity", "Stage"), max_length=64, choices=STAGES, blank=True, null=True
    )
    currency = models.CharField(
        max_length=3, choices=CURRENCY_CODES, blank=True, null=True
    )
    amount = models.DecimalField(
        _("Opportunity Amount"), decimal_places=2, max_digits=12, blank=True, null=True
    )
    lead_source = models.CharField(
        _("Source of Lead"), max_length=255, choices=SOURCES, blank=True, null=True
    )
    probability = models.IntegerField(default=0, blank=True, null=True)
    postcode = models.CharField(
        _("Post/Zip-code"), max_length=64, blank=True, null=True
    )
    # postcode = models.ManyToManyField(Contact)
    closed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    closed_on = models.DateTimeField(auto_now_add=True,blank=True, null=True)
    # applied_date = models.DateField(default=timezone.now,blank=True,verbose_name="Applied Date")
    contact_name = models.CharField(
        pgettext_lazy("Name of Contact", "Contact Name"), max_length=120, null=True
    )
    description = models.TextField(blank=True, null=True)
    assigned_to = models.ManyToManyField(User, related_name="opportunity_assigned_to")
    created_by = models.ForeignKey(
        "user.User",
        related_name="opportunity_created_by",
        on_delete=models.SET_NULL,
        null=True,
    )
    created_on = models.DateTimeField(_("Created on"), auto_now_add=True)
    is_active = models.BooleanField(default=False)
    is_converted = models.BooleanField(default=False)
    tags = models.ManyToManyField("accounts.Tags", blank=True)
    teams = models.ManyToManyField(Teams, related_name="oppurtunity_teams")

    class Meta:
        ordering = ["-created_on"]

    def __str__(self):
         return str(self.company_name)

    @property
    def created_on_arrow(self):
        return arrow.get(self.created_on).humanize()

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

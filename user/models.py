from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin, UserManager
from common.utils import *


class OfficeLocation(models.Model):
    office_location = models.CharField(verbose_name="Office Location", blank=True, null=True, max_length=255)
    office_address = models.CharField(verbose_name="Office Address", blank=True, null=True, max_length=255)

    def __str__(self):
        return str(self.office_location)

class Division(models.Model):
    division_name = models.CharField(verbose_name="Division Name", blank=True, null=True, max_length=255)
    division_class = models.CharField(verbose_name="Division Class", blank=True, null=True, max_length=255)

    def __str__(self):
        return str(self.division_name)

class Level(models.Model):
    level_name = models.CharField(verbose_name="Level Name", blank=True, null=True, max_length=255)
    level_class = models.CharField(verbose_name="Level Class", blank=True, null=True, max_length=255)

    def __str__(self):
        return str(self.level_name)



class User(AbstractBaseUser, PermissionsMixin):
    Choice = (
      ('Admin', 'Admin'),
      ('Owner', 'Owner'),
      ('HR', 'HR'),
      ('Manager', 'Manager'),
      ('TeamLead', 'TeamLead'),
      ('Executive', 'Executive'),
  )
    file_prepend = "users/profile_pics"
    username = models.CharField(max_length=100, unique=True)
    first_name = models.CharField(max_length=150, blank=True)
    last_name = models.CharField(max_length=150, blank=True)
    email = models.EmailField(max_length=255, unique=False)
    empcode = models.CharField(max_length=100, null=True)
    designation = models.CharField(max_length=100, null=True)
    short_introduction = models.CharField(max_length=200, null=True)

    is_active = models.BooleanField(default=True)
    is_admin = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    date_joined = models.DateTimeField(("date joined"), auto_now_add=True)
    role = models.CharField(max_length=50, choices=ROLES)
    profile_pic = models.FileField(
        max_length=1000, upload_to='img_url', null=True, blank=True
    )
    has_sales_access = models.BooleanField(default=False)
    has_marketing_access = models.BooleanField(default=False)
    location = models.ManyToManyField(OfficeLocation, related_name="OfficeLocation", blank=True)
    division = models.ManyToManyField(Division, related_name="Division", blank=True)
    level = models.ManyToManyField(Level, related_name="Level", blank=True)

    USERNAME_FIELD = "username"
    REQUIRED_FIELDS = [
        "email",
    ]

    objects = UserManager()

    def get_short_name(self):
        return self.username

    def documents(self):
        return self.document_uploaded.all()

    def get_full_name(self):
        full_name = None
        if self.first_name or self.last_name:
            full_name = self.first_name + " " + self.last_name
        elif self.username:
            full_name = self.username
        else:
            full_name = self.email
        return full_name

    @property
    def created_on_arrow(self):
        return arrow.get(self.date_joined).humanize()

    class Meta:
        ordering = ["-is_active"]

    def __str__(self):
        return self.username

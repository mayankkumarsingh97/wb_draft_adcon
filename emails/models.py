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

# Create your models here.

class Email(models.Model):

    from_email = models.EmailField(max_length=200)
    to_email = models.EmailField(max_length=200)
    subject = models.CharField(max_length=200)
    message = models.CharField(max_length=200)
    file = models.FileField(null=True, upload_to="files/")
    # send_time = models.DateTimeField(default=datetime.now)
    send_time = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=200, default="sent")
    important = models.BooleanField(max_length=10, default=False)

    class Meta:
        ordering = ["-id"]

    def __str__(self):
        return self.subject

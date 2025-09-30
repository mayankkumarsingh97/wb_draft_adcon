import pytz
from datetime import datetime
from datetime import datetime, timedelta

from django.utils.translation import ugettext_lazy as _
from django.conf import settings
from django.forms.models import model_to_dict
# from .custom_auth import BaseJSONWebTokenAuthentication
from rest_framework.authentication import get_authorization_header


def jwt_payload_handler(user):
    """Custom payload handler
    Token encrypts the dictionary returned by this function, and can be
    decoded by rest_framework_jwt.utils.jwt_decode_handler
    """
    return {
        "id": user.pk,
        # 'name': user.name,
        "email": user.email,
        "role": user.role,
        "has_sales_access": user.has_sales_access,
        "has_marketing_access": user.has_marketing_access,
        "file_prepend": user.file_prepend,
        "username": user.username,
        "first_name": user.first_name,
        "last_name": user.last_name,
        "is_active": user.is_active,
        "is_admin": user.is_admin,
        "is_staff": user.is_staff,
        # "date_joined"
    }


choice_clarification = (
    ('RPM', 'RPM'),
    ('Dimension', 'Dimension'),
    ('Thermal', 'Thermal'),
    ('Time_Energy', 'Time_Energy'),
    ('Pressure', 'Pressure'),
    ('Electro_Technical', 'Electro_Technical'),
    ('Volumetric', 'Volumetric'),
    ('Weight', 'Weight'),
    ('Weighing_Balance', 'Weighing_Balance'),

)


INDCHOICES = (
    ("ADVERTISING", "ADVERTISING"),
    ("AGRICULTURE", "AGRICULTURE"),
    ("APPAREL & ACCESSORIES", "APPAREL & ACCESSORIES"),
    ("AUTOMOTIVE", "AUTOMOTIVE"),
    ("BANKING", "BANKING"),
    ("BIOTECHNOLOGY", "BIOTECHNOLOGY"),
    ("BUILDING MATERIALS & EQUIPMENT", "BUILDING MATERIALS & EQUIPMENT"),
    ("CHEMICAL", "CHEMICAL"),
    ("COMPUTER", "COMPUTER"),
    ("EDUCATION", "EDUCATION"),
    ("ELECTRONICS", "ELECTRONICS"),
    ("ENERGY", "ENERGY"),
    ("ENTERTAINMENT & LEISURE", "ENTERTAINMENT & LEISURE"),
    ("FINANCE", "FINANCE"),
    ("FOOD & BEVERAGE", "FOOD & BEVERAGE"),
    ("GROCERY", "GROCERY"),
    ("HEALTHCARE", "HEALTHCARE"),
    ("INSURANCE", "INSURANCE"),
    ("LEGAL", "LEGAL"),
    ("MANUFACTURING", "MANUFACTURING"),
    ("PUBLISHING", "PUBLISHING"),
    ("REAL ESTATE", "REAL ESTATE"),
    ("SERVICE", "SERVICE"),
    ("SOFTWARE", "SOFTWARE"),
    ("SPORTS", "SPORTS"),
    ("TECHNOLOGY", "TECHNOLOGY"),
    ("TELECOMMUNICATIONS", "TELECOMMUNICATIONS"),
    ("TELEVISION", "TELEVISION"),
    ("TRANSPORTATION", "TRANSPORTATION"),
    ("VENTURE CAPITAL", "VENTURE CAPITAL"),
)

TYPECHOICES = (
    ("CUSTOMER", "CUSTOMER"),
    ("INVESTOR", "INVESTOR"),
    ("PARTNER", "PARTNER"),
    ("RESELLER", "RESELLER"),
)

ROLES = (
    ("ADMIN", "ADMIN"),
    ("USER", "USER"),
)



SITE_CHOICE = (
('-------', '-------'),
('On Site', 'On Site'),
('Lab', 'Lab'),
)

ACCOUNT_STATUS_CHOICE = (
('Open', 'Open'),
('Close', 'Close'),
)

LEAD_STATUS = (
    ("assigned", "Assigned"),
    ("in process", "In Process"),
    ("converted", "Converted"),
    ("recycled", "Recycled"),
    ("closed", "Closed"),
)


LEAD_SOURCE = (
    ("call", "Call"),
    ("email", "Email"),
    ("existing customer", "Existing Customer"),
    ("partner", "Partner"),
    ("public relations", "Public Relations"),
    ("campaign", "Campaign"),
    ("other", "Other"),
)

STATUS_CHOICE = (
    ("New", "New"),
    ("Assigned", "Assigned"),
    ("Pending", "Pending"),
    ("Closed", "Closed"),
    ("Rejected", "Rejected"),
    # ("Duplicate", "Duplicate"),
)
Quotation_Status = (
    ("Approved", "Approved"),
    ("Rejected", "Rejected"),
    ("In Process", "In Process"),
    ("Closed", "Closed"),
    # ("Rejected", "Rejected"),
    # ("Duplicate", "Duplicate"),
)
STATUS_VISIT = (
    ("Hold", "Hold"),
    ("Assigned", "Assigned"),
    ("Pending", "Pending"),
    ("Closed", "Closed"),
    ("Rejected", "Rejected"),
    # ("Duplicate", "Duplicate"),
)


STATUS_VISIT = (
    ("lab", "lab"),
    ("Site", "Site"),

)



PRIORITY_CHOICE = (
    ("Low", "Low"),
    ("Normal", "Normal"),
    ("High", "High"),
    ("Urgent", "Urgent"),
)

CASE_TYPE = (("Question", "Question"), ("Incident", "Incident"), ("Problem", "Problem"))

STAGES = (
    ("QUALIFICATION", "QUALIFICATION"),
    ("NEEDS ANALYSIS", "NEEDS ANALYSIS"),
    ("VALUE PROPOSITION", "VALUE PROPOSITION"),
    ("ID.DECISION MAKERS", "ID.DECISION MAKERS"),
    ("PERCEPTION ANALYSIS", "PERCEPTION ANALYSIS"),
    ("PROPOSAL/PRICE QUOTE", "PROPOSAL/PRICE QUOTE"),
    ("NEGOTIATION/REVIEW", "NEGOTIATION/REVIEW"),
    ("CLOSED WON", "CLOSED WON"),
    ("CLOSED LOST", "CLOSED LOST"),
)

SOURCES = (
    ("NONE", "NONE"),
    ("CALL", "CALL"),
    ("EMAIL", " EMAIL"),
    ("EXISTING CUSTOMER", "EXISTING CUSTOMER"),
    ("PARTNER", "PARTNER"),
    ("PUBLIC RELATIONS", "PUBLIC RELATIONS"),
    ("CAMPAIGN", "CAMPAIGN"),
    ("WEBSITE", "WEBSITE"),
    ("OTHER", "OTHER"),
)

EVENT_PARENT_TYPE = ((10, "Account"), (13, "Lead"), (14, "Opportunity"), (11, "Case"))

EVENT_STATUS = (
    ("Planned", "Planned"),
    ("Held", "Held"),
    ("Not Held", "Not Held"),
    ("Not Started", "Not Started"),
    ("Started", "Started"),
    ("Completed", "Completed"),
    ("Canceled", "Canceled"),
    ("Deferred", "Deferred"),
)


COUNTRIES = (



    ("IN", _("India")),
    ("BD", _("Bangladesh")),

    ("NP", _("Nepal")),

    ("LK", _("Sri Lanka")),

    ("AE", _("United Arab Emirates")),

)

CURRENCY_CODES = (

    ("INR", _("INR, Rupee")),

)

dimensioncategory = (
('External', 'External'),
('Internal', 'Internal'),
('Depth','Depth'),
('Linearity X axis','Linearity X axis'),
('Linearity Y axis','Linearity Y axis'),
('Angle Measurement','Angle Measurement'),
('Magnification','Magnification')

)

parameters = (
('u', 'u'),
('m', 'm'),
('g','g'),
('h','h')
)

value = (
('UUC', 'UUC'),
)

ranges = (
('UUC', 'UUC'),
)

IndicatedValue = (
('UUC', 'UUC'),
('STD', 'STD'),
('Difference', 'Difference')
)

Location = (
('SensorCode', 'SensorCode'),
('Channel', 'Channel'),
)

Indicated = (
('UUC', 'UUC'),
('STD.', 'STD.')
)

ValueIn = (
('Std Value A', 'Std Value A'),
('UUC Value B', 'UUC Value B'),
('Std Value A-', 'Std Value A-')
)


def return_complete_address(self):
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
            address += ", " + self.state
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


def get_client_ip(request):
    x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
    if x_forwarded_for:
        ip = x_forwarded_for.split(",")[0]
    else:
        ip = request.META.get("REMOTE_ADDR")
    return ip


def convert_to_custom_timezone(custom_date, custom_timezone, to_utc=False):
    user_time_zone = pytz.timezone(custom_timezone)
    if to_utc:
        custom_date = user_time_zone.localize(custom_date.replace(tzinfo=None))
        user_time_zone = pytz.UTC
    return custom_date.astimezone(user_time_zone)


def srfPrefix(abcd):
    abc = 'PMM/PL/1234567/' + str(abcd)
    return abc


def append_str_to(append_to: str, *args, sep=", ", **kwargs):
    """Concatenate to a string.
    Args:
        append_to(str): The string to append to.
        args(list): list of string characters to concatenate.
        sep(str): Seperator to use between concatenated strings.
        kwargs(dict): Mapping of variables with intended string values.
    Returns:
        str, joined strings seperated
    """
    append_to = append_to or ""
    result_list = [append_to] + list(args) + list(kwargs.values())
    data = False
    for item in result_list:
        if item:
            data = True
            break
    return f"{sep}".join(filter(len, result_list)) if data else ""


getsuga = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sept', 'Oct', 'Nov', 'Dec']

import statistics
import math
def pressureUncertainty(arr, masterUnc, lc ):

    ua = statistics.stdev(arr)
    ua=ua/math.sqrt(len(arr))
    ub1 = masterUnc/2
    ub2 = 0.577*lc/2
    ub3 = 0.577 * (max(arr) - min(arr))
    ub4 = max(arr)
    uc = math.sqrt(sum(map(lambda x:x*x,[ua, ub1 , ub2, ub3, ub4, ])))
    veff = pow(uc, 4)*2/pow(ua, 4)
    ue = uc*2
    cmc = 0.06
    hysterisis = max(arr) - min(arr)
    stdev = ua


    print(ua)


arrt = [ 1.980, 1.976, 1.978]
# pressureUncertainty(arrt)

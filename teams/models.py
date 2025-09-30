import arrow

from django.db import models
from common.models import User
from django.utils.translation import ugettext_lazy as _


class Teams(models.Model):
    name = models.CharField(max_length=100)
    parent = models.ForeignKey('self', null=True, on_delete=models.CASCADE, blank=True,related_name="parent_team",verbose_name="Head Team")
    teamlead = models.ForeignKey(User, related_name="team_lead", on_delete=models.SET_NULL,blank=True,null=True,verbose_name="Team Lead")
    description = models.TextField()
    users = models.ManyToManyField('user.User', related_name="user_team",blank=True,verbose_name="Team Members")
    created_on = models.DateTimeField(_("Created on"), auto_now_add=True,blank=True,null=True)
    created_by = models.ForeignKey(
        "user.User",
        related_name="teams_created",
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
    )

    class Meta:
        ordering = ("id",)

    def __str__(self):
        return self.name

    @property
    def created_on_arrow(self):
        return arrow.get(self.created_on).humanize()

    def get_users(self):
        return ",".join(
            [str(_id) for _id in list(self.users.values_list("id", flat=True))]
        )
        # return ','.join(list(self.users.values_list('id', flat=True)))

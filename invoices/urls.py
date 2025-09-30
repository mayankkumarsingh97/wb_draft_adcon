from django.urls import path
from django.conf.urls import url
from django.urls import path, re_path

from . import views


app_name = 'invoices'


urlpatterns = [
       path('invoice/<int:id>',views.invoice,name="invoice"),
     # path("", invoices_list, name="invoices_list"),
     # # path('add-work-order',views.addworkorder,name="addworkorder"),
     # path("create/", invoices_create, name="invoices_create"),
     # path("detail/<int:invoice_id>/", invoice_details, name="invoice_details"),
     # path("edit/<int:invoice_id>/", invoice_edit, name="invoice_edit"),
     # path("delete/<int:invoice_id>/", invoice_delete, name="invoice_delete"),
     # path("download/<int:invoice_id>/", invoice_download, name="invoice_download"),
     # path("send-mail/<int:invoice_id>/", invoice_send_mail, name="invoice_send_mail"),
     # path(
     #     "cancelled-mail/<int:invoice_id>/",
     #     invoice_change_status_cancelled,
     #     name="invoice_change_status_cancelled",
     # ),
     # path(
     #     "paid-mail/<int:invoice_id>/",
     #     invoice_change_status_paid,
     #     name="invoice_change_status_paid",
     # ),
     # path("comment/add/", AddCommentView.as_view(), name="add_comment"),
     # path("comment/edit/", UpdateCommentView.as_view(), name="edit_comment"),
     # path("comment/remove/", DeleteCommentView.as_view(), name="remove_comment"),
     # path("attachment/add/", AddAttachmentView.as_view(), name="add_attachment"),
     # path(
     #     "attachment/remove/", DeleteAttachmentsView.as_view(), name="remove_attachment"
     # ),
     # path("get_teams_and_users/", get_teams_and_users, name="get_teams_and_users"),
 ]

from django.urls import path

from . import views


urlpatterns = [
    path("", views.contact_form, name="contact_form"),
    path("xabarlar", views.message_list, name="xabarlar"),
]

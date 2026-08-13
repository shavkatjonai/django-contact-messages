from django.shortcuts import redirect, render

from .forms import ContactMessageForm
from .models import ContactMessage


def contact_form(request):
    if request.method == "POST":
        form = ContactMessageForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("xabarlar")
    else:
        form = ContactMessageForm()

    return render(request, "messages_app/contact_form.html", {"form": form})


def message_list(request):
    contact_messages = ContactMessage.objects.all()
    return render(
        request,
        "messages_app/message_list.html",
        {"contact_messages": contact_messages},
    )

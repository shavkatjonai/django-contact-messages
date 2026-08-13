from django import forms

from .models import ContactMessage


class ContactMessageForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["first_name", "last_name", "phone", "email", "message"]
        widgets = {
            "first_name": forms.TextInput(attrs={"placeholder": "Ismingiz"}),
            "last_name": forms.TextInput(attrs={"placeholder": "Familiyangiz"}),
            "phone": forms.TextInput(
                attrs={"placeholder": "+998 90 123 45 67", "type": "tel"}
            ),
            "email": forms.EmailInput(attrs={"placeholder": "email@example.com"}),
            "message": forms.Textarea(
                attrs={"placeholder": "Xabaringizni yozing...", "rows": 6}
            ),
        }

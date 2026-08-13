from django.db import models


class ContactMessage(models.Model):
    first_name = models.CharField("Ism", max_length=100)
    last_name = models.CharField("Familiya", max_length=100)
    phone = models.CharField("Telefon raqam", max_length=25)
    email = models.EmailField("Email manzil")
    message = models.TextField("Yuborilgan xabar")
    created_at = models.DateTimeField("Yuborilgan vaqt", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Xabar"
        verbose_name_plural = "Xabarlar"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

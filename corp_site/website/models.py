from django.db import models
from django.utils.translation import gettext_lazy as _

class Menu(models.Model):
    title = models.CharField(_("Title"), max_length=200)
    slug = models.SlugField(_("Slug"), max_length=200, unique=True)
    order = models.PositiveIntegerField(_("Order"), default=0)

    class Meta:
        verbose_name = _("Menu")
        verbose_name_plural = _("Menus")
        ordering = ['order']

    def __str__(self):
        return self.title

class Page(models.Model):
    menu = models.OneToOneField(Menu, on_delete=models.CASCADE, related_name='page', verbose_name=_("Menu"))
    title = models.CharField(_("Title"), max_length=200)
    content = models.TextField(_("Content"))
    meta_description = models.CharField(_("Meta Description"), max_length=255, blank=True)

    class Meta:
        verbose_name = _("Page")
        verbose_name_plural = _("Pages")

    def __str__(self):
        return self.title

class Contact(models.Model):
    name = models.CharField(_("Name"), max_length=100)
    email = models.EmailField(_("Email"))
    message = models.TextField(_("Message"))
    created_at = models.DateTimeField(_("Created at"), auto_now_add=True)

    class Meta:
        verbose_name = _("Contact")
        verbose_name_plural = _("Contacts")
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.email}"

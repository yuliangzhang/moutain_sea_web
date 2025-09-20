from django.db import models
from django.utils.translation import gettext_lazy as _

class Menu(models.Model):
    title = models.CharField(_("Title"), max_length=200)
    slug = models.SlugField(_("Slug"), max_length=200, unique=True)
    order = models.PositiveIntegerField(_("Order"), default=0)
    enabled = models.BooleanField(_("Enabled"), default=True)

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


class HomeContent(models.Model):
    hero_title = models.CharField(_("Hero title"), max_length=200)
    hero_subtitle = models.CharField(_("Hero subtitle"), max_length=300, blank=True)
    hero_cta_text = models.CharField(_("Hero CTA text"), max_length=100, default=_("Get Started"))
    hero_cta_url = models.CharField(_("Hero CTA URL"), max_length=200, default="/contact/")

    feature1_title = models.CharField(_("Feature 1 title"), max_length=150, blank=True)
    feature1_desc = models.TextField(_("Feature 1 description"), blank=True)
    feature2_title = models.CharField(_("Feature 2 title"), max_length=150, blank=True)
    feature2_desc = models.TextField(_("Feature 2 description"), blank=True)
    feature3_title = models.CharField(_("Feature 3 title"), max_length=150, blank=True)
    feature3_desc = models.TextField(_("Feature 3 description"), blank=True)

    class Meta:
        verbose_name = _("Home content")
        verbose_name_plural = _("Home contents")

    def __str__(self):
        return self.hero_title


class CompanySettings(models.Model):
    name = models.CharField(_("Company name"), max_length=200, default="MyCorp")
    logo = models.ImageField(_("Logo"), upload_to="logos/", blank=True, null=True)

    class Meta:
        verbose_name = _("Company settings")
        verbose_name_plural = _("Company settings")

    def __str__(self):
        return self.name

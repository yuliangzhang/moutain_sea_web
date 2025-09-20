from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from django.db import models
from django import forms
from .models import Menu, Page, Contact, HomeContent, CompanySettings

class PageInline(admin.StackedInline):
    model = Page
    extra = 0
    min_num = 0
    max_num = 1


@admin.register(Menu)
class MenuAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'order', 'enabled')
    list_editable = ('order', 'enabled')
    list_filter = ('enabled',)
    search_fields = ('title', 'slug')
    actions = ('enable_selected', 'disable_selected')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [PageInline]

    @admin.action(description=_('Enable selected menus'))
    def enable_selected(self, request, queryset):
        queryset.update(enabled=True)

    @admin.action(description=_('Disable selected menus'))
    def disable_selected(self, request, queryset):
        queryset.update(enabled=False)

@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display = ('title', 'menu')
    search_fields = ('title', 'menu__title')
    formfield_overrides = {
        models.TextField: {
            'widget': forms.Textarea(attrs={'class': 'tinymce', 'rows': 18})
        }
    }

    class Media:
        js = (
            'https://cdn.jsdelivr.net/npm/tinymce@6.8.3/tinymce.min.js',
            'admin/tinymce-init.js',
        )
        css = {
            'all': ()
        }

        # no-op

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'created_at')
    readonly_fields = ('name', 'email', 'message', 'created_at')


@admin.register(HomeContent)
class HomeContentAdmin(admin.ModelAdmin):
    list_display = ("hero_title", "hero_cta_text")


@admin.register(CompanySettings)
class CompanySettingsAdmin(admin.ModelAdmin):
    list_display = ("name",)

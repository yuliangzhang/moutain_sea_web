from .models import Menu, CompanySettings

def menu_links(request):
    links = Menu.objects.filter(enabled=True)
    settings = CompanySettings.objects.first()
    return dict(menu_links=links, company_settings=settings)

from .models import Menu

def menu_links(request):
    links = Menu.objects.all()
    return dict(menu_links=links)

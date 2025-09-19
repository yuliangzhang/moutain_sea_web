from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import TemplateView
from .models import Page
from .forms import ContactForm

class HomePageView(TemplateView):
    template_name = "website/index.html"

def page_view(request, slug):
    page = get_object_or_404(Page, menu__slug=slug)
    return render(request, 'website/page.html', {'page': page})

def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('website:contact_success')
    else:
        form = ContactForm()
    return render(request, 'website/contact.html', {'form': form})

class ContactSuccessView(TemplateView):
    template_name = "website/contact_success.html"

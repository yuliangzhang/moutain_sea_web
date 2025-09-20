from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import TemplateView
from .models import Page, HomeContent
from .forms import ContactForm

class HomePageView(TemplateView):
    template_name = "website/index.html"
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        home = HomeContent.objects.first()
        if not home:
            home = HomeContent(
                hero_title="Build. Monitor. Scale.",
                hero_subtitle="Simple tools to understand your products in production.",
                hero_cta_text="Talk to us",
                hero_cta_url="/contact/",
                feature1_title="Smart Logging",
                feature1_desc="Aggregate logs with structured context for faster debugging.",
                feature2_title="Real-time Insights",
                feature2_desc="Dashboards and alerts to keep teams in sync.",
                feature3_title="Developer Friendly",
                feature3_desc="SDKs, CLIs, and examples that get you shipping fast.",
            )
        ctx["home"] = home
        return ctx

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

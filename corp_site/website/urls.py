from django.urls import path
from . import views

app_name = 'website'

urlpatterns = [
    path('', views.HomePageView.as_view(), name='home'),
    path('contact/', views.contact_view, name='contact'),
    path('contact/success/', views.ContactSuccessView.as_view(), name='contact_success'),
    path('<slug:slug>/', views.page_view, name='page'),
]

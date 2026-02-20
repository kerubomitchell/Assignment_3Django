"""
URL configuration for clinic project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from project import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('error_404/', views.error_404 , name='error_404'),
    path('about/', views.about ,name='about'),
    path('appointment/', views.appointment ,name='appointment'),
    path('contact/', views.contact ,name='contact'),
    path('department-details/', views.department_details ,name='department-details'),
    path('deparments/', views.departments ,name='departments'),
    path('doctors/', views.doctors ,name='doctors'),
    path('faq/', views.faq ,name='faq'),
    path('gallery/', views.gallery ,name='gallery'),
    path('index/', views.gallery ,name='index'),
    path('privacy/', views.privacy ,name='privacy'),
    path('service-details/', views.service_details ,name='service-details'),
    path('services/', views.services ,name='services'),
    path('starter-page/', views.starter_page ,name='starter-page'),
    path('terms/', views.terms ,name='terms'),
    path('testimonials/', views.testimonials ,name='testimonials'),
]

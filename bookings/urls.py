from django.urls import path
from . import views  # Import the views from our own app

# This is called the URL configuration for this app.
urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('about/', views.about_page, name='about'),
    path('menu/', views.menu_page, name='menu'),
    path('contact/', views.contact_page, name='contact'),# This maps the root URL to our homepage view
    path('reserve/', views.reserve_table, name='reserve'),
    path('reserve/success/<int:reservation_id>/', views.reservation_success, name='reservation_success')
]
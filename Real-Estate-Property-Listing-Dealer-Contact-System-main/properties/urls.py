from django.urls import path
from . import views

app_name = 'properties'

urlpatterns = [
    # Public pages
    path('', views.HomeView.as_view(), name='home'),
    path('properties/', views.PropertyListView.as_view(), name='property_list'),
    path('property/<int:pk>/', views.PropertyDetailView.as_view(), name='property_detail'),
    
    # User property management
    path('dashboard/', views.DashboardView.as_view(), name='dashboard'),
    path('property/add/', views.PropertyCreateView.as_view(), name='add_property'),
    path('property/<int:pk>/edit/', views.PropertyUpdateView.as_view(), name='edit_property'),
    path('property/<int:pk>/delete/', views.PropertyDeleteView.as_view(), name='delete_property'),
    
    # Inquiries
    path('property/<int:pk>/inquiry/', views.submit_inquiry, name='submit_inquiry'),
    path('inquiry/<int:pk>/read/', views.mark_inquiry_read, name='mark_inquiry_read'),
    
    # Admin review
    path('admin-review/', views.AdminReviewView.as_view(), name='admin_review'),
    path('property/<int:pk>/approve/', views.approve_property, name='approve_property'),
    path('property/<int:pk>/reject/', views.reject_property, name='reject_property'),
    
    # API endpoints
    path('api/stats/', views.get_dashboard_stats, name='dashboard_stats'),
]

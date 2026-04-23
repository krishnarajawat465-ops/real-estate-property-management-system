from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import (
    ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView
)
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.urls import reverse_lazy
from django.db.models import Q, Count
from django.http import JsonResponse
from django.core.paginator import Paginator

from .models import Property, PropertyImage, Inquiry
from .forms import PropertyForm, PropertyImageFormSet, InquiryForm, PropertySearchForm


class HomeView(TemplateView):
    """Homepage with featured properties and search"""
    template_name = 'properties/home.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['featured_properties'] = Property.objects.filter(
            status='approved', is_featured=True
        ).select_related('owner').prefetch_related('images')[:6]
        context['recent_properties'] = Property.objects.filter(
            status='approved'
        ).select_related('owner').prefetch_related('images')[:8]
        context['search_form'] = PropertySearchForm()
        context['total_properties'] = Property.objects.filter(status='approved').count()
        context['property_types'] = Property.PROPERTY_TYPES
        context['cities'] = Property.CITY_CHOICES
        return context


class PropertyListView(ListView):
    """List properties with search and filter"""
    model = Property
    template_name = 'properties/property_list.html'
    context_object_name = 'properties'
    paginate_by = 9
    
    def get_queryset(self):
        queryset = Property.objects.filter(status='approved').select_related('owner').prefetch_related('images')
        
        # Search filters
        keyword = self.request.GET.get('keyword')
        city = self.request.GET.get('city')
        property_type = self.request.GET.get('property_type')
        min_price = self.request.GET.get('min_price')
        max_price = self.request.GET.get('max_price')
        bedrooms = self.request.GET.get('bedrooms')
        
        if keyword:
            queryset = queryset.filter(
                Q(title__icontains=keyword) |
                Q(description__icontains=keyword) |
                Q(address__icontains=keyword)
            )
        
        if city:
            queryset = queryset.filter(city=city)
        
        if property_type:
            queryset = queryset.filter(property_type=property_type)
        
        if min_price:
            queryset = queryset.filter(price__gte=min_price)
        
        if max_price:
            queryset = queryset.filter(price__lte=max_price)
        
        if bedrooms:
            queryset = queryset.filter(bedrooms__gte=bedrooms)
        
        return queryset.order_by('-created_at')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_form'] = PropertySearchForm(self.request.GET)
        context['total_results'] = self.get_queryset().count()
        return context


class PropertyDetailView(DetailView):
    """Property detail page with inquiry form"""
    model = Property
    template_name = 'properties/property_detail_v3.html'
    context_object_name = 'property'
    
    def get_queryset(self):
        return Property.objects.filter(status='approved').select_related('owner').prefetch_related('images')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['inquiry_form'] = InquiryForm()
        context['related_properties'] = Property.objects.filter(
            status='approved',
            city=self.object.city
        ).exclude(pk=self.object.pk).prefetch_related('images')[:4]
        return context


class PropertyCreateView(LoginRequiredMixin, CreateView):
    """Create new property"""
    model = Property
    form_class = PropertyForm
    template_name = 'properties/add_property.html'
    success_url = reverse_lazy('properties:dashboard')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.POST:
            context['image_formset'] = PropertyImageFormSet(
                self.request.POST, 
                self.request.FILES,
                queryset=PropertyImage.objects.none()
            )
        else:
            context['image_formset'] = PropertyImageFormSet(
                queryset=PropertyImage.objects.none()
            )
        return context
    
    def form_valid(self, form):
        context = self.get_context_data()
        image_formset = context['image_formset']
        
        form.instance.owner = self.request.user
        form.instance.status = 'pending'
        self.object = form.save()
        
        if image_formset.is_valid():
            for image_form in image_formset:
                if image_form.cleaned_data.get('image'):
                    image = image_form.save(commit=False)
                    image.property = self.object
                    image.save()
        
        messages.success(self.request, 'Property submitted successfully! It will be visible after admin approval.')
        return redirect(self.success_url)


class PropertyUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    """Edit property (owner only)"""
    model = Property
    form_class = PropertyForm
    template_name = 'properties/edit_property.html'
    success_url = reverse_lazy('properties:dashboard')
    
    def test_func(self):
        property_obj = self.get_object()
        return self.request.user == property_obj.owner
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.POST:
            context['image_formset'] = PropertyImageFormSet(
                self.request.POST,
                self.request.FILES,
                queryset=self.object.images.all()
            )
        else:
            context['image_formset'] = PropertyImageFormSet(
                queryset=self.object.images.all()
            )
        return context
    
    def form_valid(self, form):
        context = self.get_context_data()
        image_formset = context['image_formset']
        
        self.object = form.save()
        
        if image_formset.is_valid():
            for image_form in image_formset:
                if image_form.cleaned_data.get('DELETE') and image_form.instance.pk:
                    image_form.instance.delete()
                elif image_form.cleaned_data.get('image') and not image_form.cleaned_data.get('DELETE'):
                    image = image_form.save(commit=False)
                    image.property = self.object
                    image.save()
        
        messages.success(self.request, 'Property updated successfully!')
        return redirect(self.success_url)


class PropertyDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    """Delete property (owner only)"""
    model = Property
    template_name = 'properties/property_confirm_delete.html'
    success_url = reverse_lazy('properties:dashboard')
    
    def test_func(self):
        property_obj = self.get_object()
        return self.request.user == property_obj.owner
    
    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Property deleted successfully!')
        return super().delete(request, *args, **kwargs)


class DashboardView(LoginRequiredMixin, TemplateView):
    """User dashboard with properties and inquiries"""
    template_name = 'properties/dashboard.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        
        # User's properties
        context['properties'] = Property.objects.filter(owner=user).prefetch_related('images')
        context['total_properties'] = context['properties'].count()
        context['approved_count'] = context['properties'].filter(status='approved').count()
        context['pending_count'] = context['properties'].filter(status='pending').count()
        context['rejected_count'] = context['properties'].filter(status='rejected').count()
        
        # Inquiries received on user's properties
        context['inquiries'] = Inquiry.objects.filter(
            property__owner=user
        ).select_related('property', 'buyer').order_by('-created_at')
        context['unread_inquiries'] = context['inquiries'].filter(is_read=False).count()
        
        # Stats for charts
        context['status_data'] = {
            'approved': context['approved_count'],
            'pending': context['pending_count'],
            'rejected': context['rejected_count'],
        }
        
        return context


@login_required
def submit_inquiry(request, pk):
    """Submit inquiry for a property"""
    property_obj = get_object_or_404(Property, pk=pk, status='approved')
    
    if request.method == 'POST':
        form = InquiryForm(request.POST)
        if form.is_valid():
            inquiry = form.save(commit=False)
            inquiry.property = property_obj
            inquiry.buyer = request.user
            inquiry.save()
            messages.success(request, 'Your inquiry has been sent to the seller!')
            return redirect('properties:property_detail', pk=pk)
    
    return redirect('properties:property_detail', pk=pk)


@login_required
def mark_inquiry_read(request, pk):
    """Mark inquiry as read"""
    inquiry = get_object_or_404(Inquiry, pk=pk, property__owner=request.user)
    inquiry.is_read = True
    inquiry.save()
    return redirect('properties:dashboard')


class AdminReviewView(LoginRequiredMixin, UserPassesTestMixin, ListView):
    """Admin view for reviewing properties"""
    model = Property
    template_name = 'properties/admin_review.html'
    context_object_name = 'properties'
    paginate_by = 20
    
    def test_func(self):
        return self.request.user.is_staff
    
    def get_queryset(self):
        status = self.request.GET.get('status', 'pending')
        return Property.objects.filter(status=status).select_related('owner').prefetch_related('images')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['pending_count'] = Property.objects.filter(status='pending').count()
        context['approved_count'] = Property.objects.filter(status='approved').count()
        context['rejected_count'] = Property.objects.filter(status='rejected').count()
        context['total_users'] = User.objects.count()
        context['total_inquiries'] = Inquiry.objects.count()
        context['current_status'] = self.request.GET.get('status', 'pending')
        return context


from django.contrib.auth.models import User

@login_required
def approve_property(request, pk):
    """Approve property (admin only)"""
    if not request.user.is_staff:
        messages.error(request, 'You do not have permission to perform this action.')
        return redirect('properties:home')
    
    property_obj = get_object_or_404(Property, pk=pk)
    property_obj.status = 'approved'
    property_obj.save()
    messages.success(request, f'Property "{property_obj.title}" has been approved!')
    return redirect('properties:admin_review')


@login_required
def reject_property(request, pk):
    """Reject property (admin only)"""
    if not request.user.is_staff:
        messages.error(request, 'You do not have permission to perform this action.')
        return redirect('properties:home')
    
    property_obj = get_object_or_404(Property, pk=pk)
    property_obj.status = 'rejected'
    property_obj.save()
    messages.success(request, f'Property "{property_obj.title}" has been rejected!')
    return redirect('properties:admin_review')


def get_dashboard_stats(request):
    """API endpoint for dashboard statistics"""
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Unauthorized'}, status=401)
    
    user = request.user
    stats = {
        'total_properties': Property.objects.filter(owner=user).count(),
        'approved': Property.objects.filter(owner=user, status='approved').count(),
        'pending': Property.objects.filter(owner=user, status='pending').count(),
        'rejected': Property.objects.filter(owner=user, status='rejected').count(),
        'total_inquiries': Inquiry.objects.filter(property__owner=user).count(),
        'unread_inquiries': Inquiry.objects.filter(property__owner=user, is_read=False).count(),
    }
    return JsonResponse(stats)

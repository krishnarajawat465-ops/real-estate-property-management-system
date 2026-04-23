from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse


class Property(models.Model):
    """Model for property listings"""
    
    PROPERTY_TYPES = [
        ('house', 'House'),
        ('apartment', 'Apartment'),
        ('villa', 'Villa'),
        ('plot', 'Plot/Land'),
        ('commercial', 'Commercial'),
        ('office', 'Office Space'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'Pending Approval'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]
    
    CITY_CHOICES = [
        ('mumbai', 'Mumbai'),
        ('delhi', 'Delhi'),
        ('bangalore', 'Bangalore'),
        ('hyderabad', 'Hyderabad'),
        ('chennai', 'Chennai'),
        ('kolkata', 'Kolkata'),
        ('pune', 'Pune'),
        ('ahmedabad', 'Ahmedabad'),
        ('jaipur', 'Jaipur'),
        ('lucknow', 'Lucknow'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=12, decimal_places=2)
    property_type = models.CharField(max_length=20, choices=PROPERTY_TYPES)
    city = models.CharField(max_length=50, choices=CITY_CHOICES)
    address = models.CharField(max_length=300)
    bedrooms = models.PositiveIntegerField(default=0)
    bathrooms = models.PositiveIntegerField(default=0)
    area = models.PositiveIntegerField(help_text="Area in square feet")
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='properties')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Property'
        verbose_name_plural = 'Properties'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('properties:property_detail', kwargs={'pk': self.pk})
    
    @property
    def main_image(self):
        """Return the first image or None"""
        first_image = self.images.first()
        return first_image.image if first_image else None
    
    @property
    def formatted_price(self):
        """Return formatted price in Indian format"""
        if self.price >= 10000000:  # 1 Crore
            return f"₹{self.price/10000000:.2f} Cr"
        elif self.price >= 100000:  # 1 Lakh
            return f"₹{self.price/100000:.2f} L"
        else:
            return f"₹{self.price:,.0f}"


class PropertyImage(models.Model):
    """Model for property images"""
    
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='properties/')
    caption = models.CharField(max_length=200, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Property Image'
        verbose_name_plural = 'Property Images'
        ordering = ['uploaded_at']
    
    def __str__(self):
        return f"Image for {self.property.title}"


class Inquiry(models.Model):
    """Model for buyer inquiries"""
    
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='inquiries')
    buyer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='inquiries')
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Inquiry'
        verbose_name_plural = 'Inquiries'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Inquiry for {self.property.title} by {self.name}"

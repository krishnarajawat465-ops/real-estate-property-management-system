from django import forms
from django.forms import modelformset_factory
from .models import Property, PropertyImage, Inquiry


class PropertyForm(forms.ModelForm):
    """Form for creating and editing properties"""
    
    class Meta:
        model = Property
        fields = [
            'title', 'description', 'price', 'property_type',
            'city', 'address', 'bedrooms', 'bathrooms', 'area'
        ]
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter property title'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Describe your property...'
            }),
            'price': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Price in INR'
            }),
            'property_type': forms.Select(attrs={
                'class': 'form-select'
            }),
            'city': forms.Select(attrs={
                'class': 'form-select'
            }),
            'address': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Full address'
            }),
            'bedrooms': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 0
            }),
            'bathrooms': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 0
            }),
            'area': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Area in sq.ft'
            }),
        }


class PropertyImageForm(forms.ModelForm):
    """Form for property images"""
    
    class Meta:
        model = PropertyImage
        fields = ['image', 'caption']
        widgets = {
            'image': forms.FileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*'
            }),
            'caption': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Image caption (optional)'
            }),
        }


# Formset for multiple images
PropertyImageFormSet = modelformset_factory(
    PropertyImage,
    form=PropertyImageForm,
    extra=3,
    max_num=10,
    can_delete=True
)


class InquiryForm(forms.ModelForm):
    """Form for buyer inquiries"""
    
    class Meta:
        model = Inquiry
        fields = ['name', 'email', 'phone', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your Name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your Email'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your Phone Number'
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'I am interested in this property...'
            }),
        }


class PropertySearchForm(forms.Form):
    """Form for searching and filtering properties"""
    
    keyword = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Search by keyword...'
        })
    )
    
    city = forms.ChoiceField(
        required=False,
        choices=[('', 'All Cities')] + list(Property.CITY_CHOICES),
        widget=forms.Select(attrs={
            'class': 'form-select'
        })
    )
    
    property_type = forms.ChoiceField(
        required=False,
        choices=[('', 'All Types')] + list(Property.PROPERTY_TYPES),
        widget=forms.Select(attrs={
            'class': 'form-select'
        })
    )
    
    min_price = forms.DecimalField(
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Min Price'
        })
    )
    
    max_price = forms.DecimalField(
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Max Price'
        })
    )
    
    bedrooms = forms.ChoiceField(
        required=False,
        choices=[
            ('', 'Any'),
            ('1', '1+'),
            ('2', '2+'),
            ('3', '3+'),
            ('4', '4+'),
            ('5', '5+'),
        ],
        widget=forms.Select(attrs={
            'class': 'form-select'
        })
    )

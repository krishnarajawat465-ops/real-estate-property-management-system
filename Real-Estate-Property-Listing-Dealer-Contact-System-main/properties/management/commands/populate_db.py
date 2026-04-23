import random
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from properties.models import Property, PropertyImage, Inquiry
from django.utils import timezone
from django.core.files.base import ContentFile
import requests

class Command(BaseCommand):
    help = 'Populates the database with dummy data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Creating dummy data...')
        
        # Create Users
        users = []
        user_data = [
            ('john_doe', 'john@example.com', 'John', 'Doe'),
            ('jane_smith', 'jane@example.com', 'Jane', 'Smith'),
            ('mike_wilson', 'mike@example.com', 'Mike', 'Wilson'),
            ('sarah_jones', 'sarah@example.com', 'Sarah', 'Jones'),
            ('david_brown', 'david@example.com', 'David', 'Brown'),
        ]
        
        for username, email, first, last in user_data:
            user, created = User.objects.get_or_create(
                username=username,
                email=email,
                defaults={
                    'first_name': first,
                    'last_name': last
                }
            )
            if created:
                user.set_password('password123')
                user.save()
                self.stdout.write(f'Created user: {username}')
            users.append(user)
            
        # Property Data
        cities = ['mumbai', 'delhi', 'bangalore', 'hyderabad', 'chennai', 'pune']
        types = ['house', 'apartment', 'villa', 'plot', 'commercial', 'office']
        
        titles = [
            'Luxury Villa with Sea View', 'Modern Apartment in City Center', 
            'Spacious Family Home', 'Premium Office Space', 
            'Cozy Studio Apartment', 'Commercial Shop in Prime Location',
            'Beautiful Garden House', 'High-rise Penthouse',
            'Affordable 2BHK Flat', 'Exclusive Gated Community Plot'
        ]
        
        descriptions = [
            'Experience luxury living at its finest. This property features state-of-the-art amenities and breathtaking views.',
            'Perfect for families, this home offers spacious rooms, a modern kitchen, and a private garden.',
            'Located in the heart of the city, this property provides easy access to shopping malls, schools, and hospitals.',
            'A great investment opportunity! This property is located in a rapidly developing area with high appreciation potential.',
            'Designed for modern lifestyles, this property comes with smart home features and premium finishes.'
        ]
        
        # Create Properties
        properties = []
        for i in range(15):
            owner = random.choice(users)
            prop = Property.objects.create(
                title=random.choice(titles),
                description=random.choice(descriptions),
                price=random.randint(2000000, 50000000),
                property_type=random.choice(types),
                city=random.choice(cities),
                address=f'{random.randint(1, 999)}, Park Avenue, {random.choice(cities).title()}',
                bedrooms=random.randint(1, 5),
                bathrooms=random.randint(1, 4),
                area=random.randint(500, 5000),
                owner=owner,
                status=random.choice(['approved', 'approved', 'approved', 'pending', 'rejected']),
                is_featured=random.choice([True, False, False]),
                created_at=timezone.now() - timezone.timedelta(days=random.randint(0, 30))
            )
            properties.append(prop)
            self.stdout.write(f'Created property: {prop.title}')
            
            # Add Images (using placeholder URLs)
            # We'll just create PropertyImage objects but without actual files to avoid network calls/storage issues
            # Or we can use a placeholder image if available. 
            # For now, let's rely on the template fallback or just create empty records which might be an issue.
            # Better approach: The template uses a fallback if image doesn't exist.
            # But let's try to add at least one image record per property so the carousel logic works if we had images.
            # Since we can't easily download images without network, we will skip creating PropertyImage objects 
            # and rely on the template's fallback image: 
            # <img src="https://images.unsplash.com/..." ...>
            
        # Create Inquiries
        for _ in range(20):
            prop = random.choice(properties)
            buyer = random.choice(users)
            if buyer != prop.owner:
                Inquiry.objects.create(
                    property=prop,
                    buyer=buyer,
                    name=f"{buyer.first_name} {buyer.last_name}",
                    email=buyer.email,
                    phone=f"+91 {random.randint(7000000000, 9999999999)}",
                    message="I am interested in this property. Please contact me.",
                    is_read=random.choice([True, False])
                )
                
        self.stdout.write(self.style.SUCCESS('Successfully populated database with dummy data'))

# 🏠 Real Estate Property Listing & Dealer Contact System

A complete Django-based Real Estate website for property listings, user authentication, inquiry system, and admin management.

![Django](https://img.shields.io/badge/Django-4.2+-green.svg)
![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 📋 Features

### Public Module
- ✅ Homepage with featured properties
- ✅ Advanced search (location, property type, price range)
- ✅ Property filtering and pagination
- ✅ Property details with image gallery
- ✅ Contact seller functionality

### User Module (Buyers/Sellers)
- ✅ User registration and authentication
- ✅ Personal dashboard with statistics
- ✅ Add, edit, and delete properties
- ✅ Multiple image upload per property
- ✅ View and manage inquiries

### Admin Module
- ✅ Django admin panel integration
- ✅ Approve/Reject property listings
- ✅ Manage users and inquiries
- ✅ Dashboard with Chart.js statistics
- ✅ Custom admin actions

## 🛠️ Technology Stack

- **Framework**: Django 4.2+
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Database**: SQLite (default) / MySQL
- **Charts**: Chart.js
- **Forms**: Django Crispy Forms + Bootstrap 5
- **Authentication**: Django Built-in Auth

## 📁 Project Structure

```
RealEstate/
├── realestate/              # Project configuration
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── properties/              # Main app
│   ├── models.py           # Property, PropertyImage, Inquiry
│   ├── views.py            # CBVs for CRUD operations
│   ├── forms.py            # Property, Inquiry, Search forms
│   ├── admin.py            # Custom admin configuration
│   └── templates/properties/
├── accounts/                # User authentication app
│   ├── forms.py            # SignUpForm
│   ├── views.py            # Auth views
│   └── templates/accounts/
├── media/                   # Uploaded images
├── static/                  # Static files
├── requirements.txt
└── manage.py
```

## 🚀 Installation

### 1. Clone the Repository
```bash
cd /path/to/RealEstate
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser
```bash
python manage.py createsuperuser
```

### 6. Run Development Server
```bash
python manage.py runserver
```

### 7. Access the Application
- **Website**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/

## 📊 Database Models

### Property
| Field | Type | Description |
|-------|------|-------------|
| title | CharField | Property title |
| description | TextField | Property description |
| price | DecimalField | Price in INR |
| property_type | CharField | house/apartment/villa/plot/commercial/office |
| city | CharField | City from predefined list |
| address | CharField | Full address |
| bedrooms | PositiveIntegerField | Number of bedrooms |
| bathrooms | PositiveIntegerField | Number of bathrooms |
| area | PositiveIntegerField | Area in sq.ft |
| owner | ForeignKey(User) | Property owner |
| status | CharField | pending/approved/rejected |
| is_featured | BooleanField | Featured property flag |

### PropertyImage
| Field | Type | Description |
|-------|------|-------------|
| property | ForeignKey(Property) | Related property |
| image | ImageField | Property image |
| caption | CharField | Image caption |

### Inquiry
| Field | Type | Description |
|-------|------|-------------|
| property | ForeignKey(Property) | Related property |
| buyer | ForeignKey(User) | Inquiring user |
| name | CharField | Buyer name |
| email | EmailField | Buyer email |
| phone | CharField | Buyer phone |
| message | TextField | Inquiry message |
| is_read | BooleanField | Read status |

## 🔐 User Permissions

| Action | Anonymous | User | Owner | Admin |
|--------|-----------|------|-------|-------|
| View Properties | ✅ | ✅ | ✅ | ✅ |
| Add Property | ❌ | ✅ | ✅ | ✅ |
| Edit Property | ❌ | ❌ | ✅ | ✅ |
| Delete Property | ❌ | ❌ | ✅ | ✅ |
| Send Inquiry | ❌ | ✅ | ✅ | ✅ |
| Approve/Reject | ❌ | ❌ | ❌ | ✅ |

## 📸 Screenshots

The application features:
- Modern glassmorphism UI design
- Responsive layout for all devices
- Interactive Chart.js dashboards
- Beautiful property cards with hover effects
- Smooth animations and transitions

## 🎨 Design Features

- **Color Scheme**: Purple gradient (#667eea → #764ba2)
- **Typography**: Poppins font family
- **Components**: Custom designed cards, buttons, forms
- **Animations**: Fade-in, slide-up effects
- **Charts**: Doughnut and bar charts for statistics

## 📝 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Homepage |
| `/properties/` | GET | Property list with filters |
| `/property/<id>/` | GET | Property detail |
| `/property/add/` | GET/POST | Add property |
| `/property/<id>/edit/` | GET/POST | Edit property |
| `/property/<id>/delete/` | GET/POST | Delete property |
| `/dashboard/` | GET | User dashboard |
| `/admin-review/` | GET | Admin review panel |
| `/accounts/signup/` | GET/POST | User registration |
| `/accounts/login/` | GET/POST | User login |
| `/accounts/logout/` | GET | User logout |

## 🔧 Configuration

### settings.py Key Settings
```python
# Static files
STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / 'static']

# Media files
MEDIA_URL = 'media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Authentication
LOGIN_REDIRECT_URL = 'properties:dashboard'
LOGOUT_REDIRECT_URL = 'properties:home'
LOGIN_URL = 'accounts:login'
```


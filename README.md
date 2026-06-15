# Psychologist Institute Website

A professional, responsive website for a psychologist institute built with **Django** and **Bootstrap 5**.

## Features

- **Responsive Design** – Beautiful, mobile-friendly layout with animations
- **Appointment Booking** – Users can book consultations with date/time selection
- **Services & Pricing** – Display available services with prices and durations
- **Contact System** – Contact form with email and WhatsApp integration
- **User Authentication** – Login/Register with User and Admin roles
- **Admin Dashboard** – Analytics, appointment management, user management, and message inbox
- **Dynamic Content** – Editable site settings (logo, slogan, contact info) from admin

## Tech Stack

- **Backend:** Python / Django
- **Frontend:** Bootstrap 5, AOS animations, Chart.js
- **Database:** SQLite (default, upgradeable to PostgreSQL)
- **Deployment:** Gunicorn + WhiteNoise (ready for Render, Railway, Heroku)

## Quick Start

```bash
# Clone the repository
git clone https://github.com/ebodeadaerika/PSYCHOLOGIST_WEB.git
cd PSYCHOLOGIST_WEB

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Seed database with sample data
python manage.py seed_data

# Run development server
python manage.py runserver
```

Visit `http://localhost:8000` to view the site.

## Default Admin Credentials

After running `seed_data`:
- **Username:** admin
- **Password:** admin123456

**Change the password immediately in production!**

## Project Structure

```
psychologist_institute/
├── accounts/          # User authentication & profiles
├── appointments/      # Services, time slots, bookings
├── core/              # Home, about, contact pages & site settings
├── dashboard/         # Admin dashboard with analytics
├── templates/         # HTML templates
├── static/            # CSS, JS, images
├── manage.py
├── requirements.txt
├── Procfile           # For deployment
└── README.md
```

## Deployment

### Render / Railway

1. Push code to GitHub
2. Connect the repo on Render/Railway
3. Set environment variables:
   - `DJANGO_SECRET_KEY` – A strong random secret key
   - `DJANGO_DEBUG` – `False`
   - `DJANGO_ALLOWED_HOSTS` – Your domain
4. The `Procfile` handles running migrations and starting gunicorn

### Updating Without Disruption

Push changes to GitHub → the platform auto-deploys with zero downtime:
```bash
git add .
git commit -m "Update feature"
git push origin main
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DJANGO_SECRET_KEY` | Secret key for Django | Dev key (change in prod!) |
| `DJANGO_DEBUG` | Debug mode | `True` |
| `DJANGO_ALLOWED_HOSTS` | Allowed hosts (comma-separated) | `*` |
| `WHATSAPP_NUMBER` | WhatsApp number for chat | `+237600000000` |
| `EMAIL_HOST_USER` | SMTP email address | _(empty)_ |
| `EMAIL_HOST_PASSWORD` | SMTP email password | _(empty)_ |

## Maintenance

- **Admin Panel:** `/admin/` – Manage all data
- **Dashboard:** `/dashboard/` – Visual analytics and management
- **Update Services:** Add/edit services from Django Admin
- **Update Site Info:** Change logo, slogan, contact info from Site Settings

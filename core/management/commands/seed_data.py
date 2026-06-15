import datetime
from django.core.management.base import BaseCommand
from accounts.models import User
from appointments.models import Service, TimeSlot
from core.models import SiteSettings, Testimonial


class Command(BaseCommand):
    help = 'Seed the database with initial data'

    def handle(self, *args, **options):
        # Site settings
        SiteSettings.load()
        self.stdout.write(self.style.SUCCESS('Site settings created'))

        # Services
        services_data = [
            {
                'name': 'Individual Therapy',
                'description': 'One-on-one sessions with a licensed psychologist to address personal challenges, anxiety, depression, and emotional well-being.',
                'duration_minutes': 60,
                'price': 25000,
            },
            {
                'name': 'Couples Therapy',
                'description': 'Collaborative sessions designed to improve communication, resolve conflicts, and strengthen your relationship.',
                'duration_minutes': 90,
                'price': 35000,
            },
            {
                'name': 'Family Therapy',
                'description': 'Family-focused sessions to address dynamics, improve relationships, and create a healthier home environment.',
                'duration_minutes': 90,
                'price': 40000,
            },
            {
                'name': 'Child & Adolescent Therapy',
                'description': 'Specialized therapy for children and teenagers dealing with behavioral issues, academic stress, or emotional challenges.',
                'duration_minutes': 45,
                'price': 20000,
            },
            {
                'name': 'Stress & Anxiety Management',
                'description': 'Learn effective coping strategies and techniques to manage stress and anxiety in your daily life.',
                'duration_minutes': 60,
                'price': 25000,
            },
            {
                'name': 'Psychological Assessment',
                'description': 'Comprehensive psychological evaluation and testing to understand cognitive, emotional, and behavioral patterns.',
                'duration_minutes': 120,
                'price': 50000,
            },
        ]
        for data in services_data:
            Service.objects.get_or_create(name=data['name'], defaults=data)
        self.stdout.write(self.style.SUCCESS(f'{len(services_data)} services created'))

        # Time slots (Mon-Fri, 8am-5pm, hourly)
        count = 0
        for day in range(5):  # Monday to Friday
            for hour in range(8, 17):
                _, created = TimeSlot.objects.get_or_create(
                    day_of_week=day,
                    start_time=datetime.time(hour, 0),
                    defaults={'end_time': datetime.time(hour + 1, 0)}
                )
                if created:
                    count += 1
        # Saturday half day
        for hour in range(8, 13):
            _, created = TimeSlot.objects.get_or_create(
                day_of_week=5,
                start_time=datetime.time(hour, 0),
                defaults={'end_time': datetime.time(hour + 1, 0)}
            )
            if created:
                count += 1
        self.stdout.write(self.style.SUCCESS(f'{count} time slots created'))

        # Testimonials
        testimonials_data = [
            {
                'name': 'Marie A.',
                'text': 'The therapy sessions completely changed my perspective on life. The psychologists here are truly compassionate and professional.',
                'rating': 5,
            },
            {
                'name': 'Jean-Pierre K.',
                'text': 'I was skeptical at first, but the couples therapy saved our marriage. Highly recommended for anyone going through relationship difficulties.',
                'rating': 5,
            },
            {
                'name': 'Aisha M.',
                'text': 'My daughter has shown incredible improvement since starting therapy here. The child therapy program is exceptional.',
                'rating': 5,
            },
            {
                'name': 'Emmanuel B.',
                'text': 'The stress management techniques I learned here have been invaluable for my career and personal life.',
                'rating': 4,
            },
        ]
        for data in testimonials_data:
            Testimonial.objects.get_or_create(name=data['name'], defaults=data)
        self.stdout.write(self.style.SUCCESS(f'{len(testimonials_data)} testimonials created'))

        # Create admin user
        if not User.objects.filter(username='admin').exists():
            admin = User.objects.create_superuser(
                username='admin',
                email='admin@psychinstitute.com',
                password='admin123456',
                first_name='Admin',
                last_name='User',
                role='admin',
            )
            self.stdout.write(self.style.SUCCESS(f'Admin user created: admin / admin123456'))
        else:
            self.stdout.write(self.style.WARNING('Admin user already exists'))

        self.stdout.write(self.style.SUCCESS('Database seeded successfully!'))

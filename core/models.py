from django.db import models


class SiteSettings(models.Model):
    site_name = models.CharField(max_length=200, default='PsychoInstitute')
    slogan = models.CharField(max_length=300, default='Your Mental Health, Our Priority')
    logo = models.ImageField(upload_to='site/', blank=True, null=True)
    about_text = models.TextField(
        default='We are a team of dedicated psychologists committed to providing '
                'exceptional mental health services. Our institute offers a safe, '
                'confidential, and supportive environment for individuals seeking help.'
    )
    about_image = models.ImageField(upload_to='site/', blank=True, null=True)
    email = models.EmailField(default='contact@psychinstitute.com')
    phone = models.CharField(max_length=20, default='+237 600 000 000')
    whatsapp = models.CharField(max_length=20, default='+237600000000')
    address = models.TextField(default='Douala, Cameroon')
    facebook = models.URLField(blank=True)
    instagram = models.URLField(blank=True)
    twitter = models.URLField(blank=True)

    class Meta:
        verbose_name = 'Site Settings'
        verbose_name_plural = 'Site Settings'

    def __str__(self):
        return self.site_name

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class Testimonial(models.Model):
    name = models.CharField(max_length=100)
    text = models.TextField()
    rating = models.PositiveIntegerField(default=5)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.rating} stars"


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.subject}"

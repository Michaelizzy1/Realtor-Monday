from django.db import models


class Land(models.Model):
    STATUS_CHOICES = [
        ('available', 'Available'),
        ('sold', 'Sold'),
        ('under_offer', 'Under Offer'),
    ]
    LAND_TYPE_CHOICES = [
        ('residential', 'Residential'),
        ('commercial', 'Commercial'),
        ('agricultural', 'Agricultural'),
        ('industrial', 'Industrial'),
        ('mixed_use', 'Mixed Use'),
    ]

    title = models.CharField(max_length=200)
    land_type = models.CharField(max_length=50, choices=LAND_TYPE_CHOICES, default='residential')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='available')
    price = models.DecimalField(max_digits=12, decimal_places=2)
    location = models.CharField(max_length=200)
    size_sqm = models.DecimalField(max_digits=10, decimal_places=2, help_text="Size in square metres")
    description = models.TextField()
    features = models.TextField(blank=True, help_text="Comma-separated list of features")
    image = models.ImageField(upload_to='lands/', blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    def get_features_list(self):
        if self.features:
            return [f.strip() for f in self.features.split(',')]
        return []

    class Meta:
        ordering = ['-created_at']


class Enquiry(models.Model):
    land = models.ForeignKey(Land, on_delete=models.SET_NULL, null=True, blank=True, related_name='enquiries')
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    def __str__(self):
        return f"Enquiry from {self.name} ({self.created_at.date()})"

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Enquiries'

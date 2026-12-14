from django.db import models
from HrMgmtPortal import settings
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta

# Create your models here.
class Company(models.Model):
    STATUS_CHOICES = (
        ('active','Active'),
        ('inactive','Inactive'),
    )
    company_name = models.CharField(max_length=255)
    role = models.CharField(max_length=255)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    tech_stack = models.CharField(max_length=255)
    address = models.CharField(max_length=255)
    year_of_passing = models.IntegerField()

    # foreignkey to the logged-in user who added the company
    added_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='companies')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES,
                              default='active')

    def __str__(self):
        return f"{self.company_name} - {self.role}"

    def auto_update_status(self):
        """Auto change Active → Inactive after 48 hours"""
        if timezone.now() >= self.created_at + timedelta(hours=24):
            if self.status != 'inactive':
                self.status = 'inactive'
                self.save()
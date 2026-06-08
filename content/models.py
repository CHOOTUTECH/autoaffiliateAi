from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=255)

    affiliate_url = models.URLField()

    description = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class GeneratedContent(models.Model):

    CONTENT_TYPES = (
        ('review', 'Product Review'),
        ('pinterest', 'Pinterest Pin'),
        ('article', 'SEO Article'),
        ('email', 'Email Sequence'),
        ('landing', 'Landing Page'),
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    content_type = models.CharField(
        max_length=20,
        choices=CONTENT_TYPES
    )

    prompt = models.TextField()

    generated_text = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.content_type}"

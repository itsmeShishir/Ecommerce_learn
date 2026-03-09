from django.db import models
from categories.models import Category
from core.models import BaseModels
from django.core.exceptions import ValidationError
# Create your models here.

class Product(BaseModels):
    name = models.CharField(max_length=255)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='product_images/', blank=True, null=True)
    discount = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)
    stock = models.PositiveIntegerField(default=0)

    def clean(self):
        if self.discount < 0 or self.discount > 100:
            raise ValidationError(
                'Discount must be between 0 and 100.'
            )

    class Meta:
        constraints = [
            models.CheckConstraint(
                check=models.Q(stock__gte=0),
                name='stock_non_negative'
            )
        ]
        verbose_name_plural = "Products"
        ordering = ['created_at']
    # how does this work?
    # The clean method is called before saving the model instance. 
    # It checks if the discount value is between 0 and 100. If it's not, it raises a ValidationError, 
    # which prevents the model from being saved with invalid data. This ensures that the discount 
    # field always contains a valid percentage value.
    def save(self, *args, **kwargs):
        self.full_clean()  # This will call the clean method to validate the model
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
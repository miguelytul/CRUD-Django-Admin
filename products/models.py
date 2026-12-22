from django.db import models

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=255, default="Produto sem nome")
    price = models.DecimalField(decimal_places=2, max_digits=10, default=0.00)
    description = models.TextField(default="")
    stock = models.IntegerField(default=0)

    def __str__(self):
        return self.name



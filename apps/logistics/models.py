from django.db import models


class Shipment(models.Model):

    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("delivered", "Delivered"),
        ("delayed", "Delayed"),
    ]

    shipment_id = models.CharField(max_length=50, unique=True)
    vehicle_id = models.CharField(max_length=50)

    origin = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)

    dispatch_date = models.DateField()
    delivery_date = models.DateField(null=True, blank=True)

    distance_km = models.DecimalField(max_digits=10, decimal_places=2)
    fuel_used_liters = models.DecimalField(max_digits=10, decimal_places=2)

    delivery_status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.shipment_id
from django.db import models
from django.contrib.auth.models import User
import datetime

# Create your models here.

class Product(models.Model):
    """
    Represents a menu item (e.g., Coffee, Pastry)
    """
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.name

# A NEW MODEL >>>> TABLE

class Table(models.Model):
    """"
    Represents a table in the cafe (e.g., Table 1, capacity, window seat)
    """

    number = models.IntegerField(unique=True)  # e.g., 1, 2, 3
    capacity = models.IntegerField()  # e.g., 2, 4, 6 people
    description = models.CharField(max_length=200, blank=True)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"Table {self.number} ({self.capacity}-seater)"

#  A NEW MODEL >>>> RESERVATION

class Reservation(models.Model):
    """
    Represents a reservation made by a customer
    """

    # 1. Links to other models
    customer = models.ForeignKey(User, on_delete=models.CASCADE)
    table = models.ForeignKey(Table, on_delete=models.CASCADE)

    # 2. Date and Time
    date = models.DateField()
    # Let's create time slots (e.g., 09:00, 10:00, 11:00...)
    TIME_SLOTS = [
        (datetime.time(9, 0), '9:00 AM'),
        (datetime.time(10, 0), '10:00 AM'),
        (datetime.time(11, 0), '11:00 AM'),
        (datetime.time(12, 0), '12:00 PM'),
        (datetime.time(13, 0), '1:00 PM'),
        (datetime.time(14, 0), '2:00 PM'),
        (datetime.time(15, 0), '3:00 PM'),
        (datetime.time(16, 0), '4:00 PM'),
        (datetime.time(17, 0), '5:00 PM'),
    ]
    time_slot = models.TimeField(choices=TIME_SLOTS)

    # 3. Reservation Details
    number_of_guests = models.IntegerField()
    special_requests = models.TextField(blank=True, max_length=500)

    # 4. Status
    STATUS_CHOICES = [
        ('confirmed', 'Confirmed'),
        ('seated', 'Seated'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='confirmed')

    # 5. Timestamps (Automatically added!)
    created_at = models.DateTimeField(auto_now_add=True)  # Sets on creation
    updated_at = models.DateTimeField(auto_now=True)  # Updates on every save

    def __str__(self):
        return f"Reservation for {self.customer.username} at {self.table} on {self.date} at {self.time_slot}"

    class Meta:
        # This helps avoid double-booking!
        unique_together = ['table', 'date', 'time_slot']


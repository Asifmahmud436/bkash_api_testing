from django.db import models

IceCream_Type = [
    ("Vanilla","Vanilla"),
    ("Chocolate","Chocolate"),
    ("Strawberry","Strawberry"),
]

class IceCream(models.Model):
    name = models.CharField(max_length=250)
    type = models.TextField(max_length=2, choices=IceCream_Type)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name


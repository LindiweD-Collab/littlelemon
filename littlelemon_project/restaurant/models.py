from django.db import models

class Menu(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(max_length=1000)
    # For simplicity in this lab, we use a URL or CharField for the image 
    # unless you want to set up full media uploads.
    image = models.CharField(max_length=255) 

    def __str__(self):
        return self.name

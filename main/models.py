# main/models.py
from fileinput import filename
from django.db import models
from django.utils import timezone
import os
from PIL import Image
import random
from django.core.files import File

def upload_to(instance, filename):
    base, ext = os.path.splitext(filename)
    return f'uploads/{instance.__class__.__name__.lower()}/{timezone.now().strftime("%Y%m%d%H%M%S")}{ext}'

class Project(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to=upload_to, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)  # save to get file path
        if self.image:
            self.resize_crop_image(self.image.path)

    def resize_crop_image(self, path):
        # Crop/resize to 450x350
        try:
            img = Image.open(path)
            target_w, target_h = 450, 350
            img_ratio = img.width / img.height
            target_ratio = target_w / target_h

            # crop to same ratio first
            if img_ratio > target_ratio:
                # image too wide -> crop sides
                new_width = int(target_ratio * img.height)
                left = (img.width - new_width) // 2
                img = img.crop((left, 0, left + new_width, img.height))
            else:
                # image too tall -> crop top/bottom
                new_height = int(img.width / target_ratio)
                top = (img.height - new_height) // 2
                img = img.crop((0, top, img.width, top + new_height))

            img = img.resize((target_w, target_h), Image.ANTIALIAS)
            img.save(path)
        except Exception:
            pass

    def __str__(self):
        return self.name
    

class Client(models.Model):
    name = models.CharField(max_length=255)
    designation = models.CharField(max_length=255, blank=True)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to=upload_to, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
 

def upload_to(instance, filename):
    return f'clients/{filename}'

class Client(models.Model):
    name = models.CharField(max_length=255)
    designation = models.CharField(max_length=255, blank=True)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to=upload_to, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def image_url(self):
        if self.image:
            return self.image.url

# class Client(models.Model):
#     name = models.CharField(max_length=255)
#     designation = models.CharField(max_length=255, blank=True)
#     description = models.TextField(blank=True)
#     image = models.ImageField(upload_to=upload_to, blank=True, null=True)
#     created_at = models.DateTimeField(auto_now_add=True)

#     def save(self, *args, **kwargs):
#         super().save(*args, **kwargs)
#         if self.image:
#             try:
#                 img = Image.open(self.image.path)
#                 img.thumbnail((450, 450), Image.ANTIALIAS)
#                 img.save(self.image.path)
#             except Exception:
#                 pass

    def __str__(self):
        return self.name

class Contact(models.Model):
    fullname = models.CharField(max_length=255)
    email = models.EmailField()
    mobile = models.CharField(max_length=50, blank=True)
    city = models.CharField(max_length=100, blank=True)
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f'{self.fullname} - {self.email}'

class Subscriber(models.Model):
    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.email


# Create your models here.

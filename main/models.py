from django.db import models

class Banner(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to="banners/")
class Works(models.Model):
    image = models.ImageField(upload_to="")
    title = models.CharField(max_length=200)
    subtitle = models.TextField()
    link = models.URLField()


class About(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    name = models.CharField(max_length=200)
    birthday = models.DateField()
    country = models.CharField(max_length=200)
    language = models.CharField(max_length=200,null=True, blank=True)
    image = models.ImageField(upload_to="")

class Service(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

    def __str__(self):
        return self.title

class Skills(models.Model):
    name = models.CharField(max_length=200)
    persentage = models.IntegerField()

class Social(models.Model):
    icon = models.ImageField(upload_to="")
    name = models.CharField(max_length=400)
    value = models.CharField(max_length=100)

class Contacts(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    massage = models.TextField()
    is_read = models.BooleanField(default=False)
    
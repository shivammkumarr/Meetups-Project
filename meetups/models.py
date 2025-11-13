from django.db import models
import datetime

# Create your models here.
class Location(models.Model):
    name = models.CharField(max_length=200)
    address = models.CharField(max_length=300)

    def __str__(self):
        return f'{self.name} - {self.address}'

class Participant(models.Model):
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.email
    
class Meetup(models.Model):
    title = models.CharField( max_length=50)
    organizer_field= models.EmailField()
    date = models.DateField(default=datetime.date.today)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    image = models.ImageField(upload_to='images', null=True, blank=True)
    location = models.ForeignKey(Location, on_delete=models.CASCADE, null=True, blank=True)
    participants = models.ManyToManyField(Participant, blank=True)

    def __str__(self):
        return f'{self.title} - {self.slug}'
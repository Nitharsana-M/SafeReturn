from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Missing_person(models.Model):
    
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=100)
    last_seen_location = models.CharField(max_length=200)
    last_seen_date = models.DateField()
    last_seen_time = models.TimeField()
    description = models.TextField()
    photo = models.ImageField(upload_to='missing_persons/')
    contact_name = models.CharField(max_length=100)
    contact_phone = models.CharField(max_length=15)
    contact_email = models.EmailField()

class Profile(models.Model):

    ROLE_CHOICES = (
        ('citizen','Citizen'),
        ('police','Police'),
    )

    STATUS_CHOICES = (
        ('Approved','Approved'),
        ('Pending','Pending'),
        ('Rejected','Rejected'),
    )

    user = models.OneToOneField(User,on_delete=models.CASCADE)
    role = models.CharField(max_length=20,choices=ROLE_CHOICES)
    status = models.CharField(max_length=20,choices=STATUS_CHOICES,default='approved')
    police_id = models.CharField(max_length=20,blank=True, null=True)
    police_station = models.CharField(max_length=100,blank=True, null=True)

    def __str__(self):
        return self.user.username

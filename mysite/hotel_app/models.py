from django.contrib.auth.models import AbstractUser
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

class UserProfile(AbstractUser):
    phone_number = PhoneNumberField(region='KG', default='+996')
    age = models.PositiveSmallIntegerField(default=0)
    profile_image = models.ImageField(upload_to='profile_image/')
    ROLE_CHOICES = (
    ('client', 'client'),
    ('owner', 'owner')
    )
    role = models.CharField(max_length=7, choices=ROLE_CHOICES, default='client')

class Country(models.Model):
    country_name = models.CharField(max_length=32, unique=True)
    country_image = models.ImageField(upload_to='country_image')

    def __str__(self):
        return self.country_name

class City(models.Model):
    city_name = models.CharField(max_length=32, unique=True)
    city_image = models.ImageField(upload_to='city_images/')

    def __str__(self):
        return self.city_name

class Service(models.Model):
    service_name = models.CharField(max_length=32)
    service_image = models.ImageField(upload_to='service_images/')

    def __str__(self):
        return self.service_name

class Hotel(models.Model):
    country = models.ForeignKey(Country, on_delete=models.CASCADE)
    city = models.ForeignKey(City, on_delete=models.CASCADE)
    service = models.ManyToManyField(Service)
    hotel_name = models.CharField(max_length=32)
    description = models.TextField()
    address = models.TextField()
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    hotel_images = models.ImageField(upload_to='hotel_images/')

    def __str__(self):
        return f'{self.country}, {self.hotel_name}'

    def get_avg_rating(self):
        reviews = self.reviews.all()
        if reviews:
            return sum([i.stars for i in reviews]) / reviews.count()
        return 0

    def get_count_rating(self):
        reviews = self.reviews.all()
        if reviews:
            return reviews.count()
        return 0

    

class ImagesHotel(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='images_hotel')
    image = models.ImageField(upload_to='images_hotel')
    
class Room(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='rooms')
    room_number = models.PositiveSmallIntegerField(default=0)
    ROOM_TYPE = (
    ('Одноместный', 'Одноместный'),
    ('Двухместный', 'Двухместный'),
    ('Семейный', 'Семейный'),
    ('Люкс', 'Люкс'),
    )
    room_type = models.CharField(max_length=15, choices=ROOM_TYPE)
    ROOM_STATUS = (
    ('Свободень', 'Свободень'),
    ('Забронировано', 'Забронировано')
    )
    room_status = models.CharField(max_length=15, choices=ROOM_STATUS, default='Свободень')
    room_image = models.ImageField(upload_to='room_image/')
    price = models.PositiveSmallIntegerField(default=0)

    def __str__(self):
        return f'{self.hotel} | {self.room_number} | {self.room_status}'

class ImagesRoom(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='images_room/')


class Review(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='reviews')
    comment = models.TextField(null=True, blank=True)
    stars = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1, 11)], null=True, blank=True)

    def __str__(self):
        return f'{self.user}: {self.comment}'

class BookingHotel(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    date_get = models.DateField()
    date_out = models.DateField()
    older = models.PositiveSmallIntegerField(default=0)
    kids = models.PositiveSmallIntegerField(default=0)

    def __str__(self):
        return f'{self.user} | {self.room}'





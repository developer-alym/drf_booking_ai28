from .models import (UserProfile, Country, City, Service,
                     Hotel, ImagesHotel, Room, ImagesRoom, Review, BookingHotel)
from rest_framework import serializers

from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate

class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username', 'email', 'password', 'first_name', 'last_name', 'age',
                  'phone_number', 'role']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class UserProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username']

class CountrySerializers(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['id', 'country_name']

class CitySerializers(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['id', 'city_name']

class ServiceSerializers(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ['id', 'service_name', 'service_image']

class HotelListSerializers(serializers.ModelSerializer):
    country = CountrySerializers()
    city = CitySerializers()
    get_avg_rating = serializers.SerializerMethodField()
    get_count_rating = serializers.SerializerMethodField()

    class Meta:
        model = Hotel
        fields = ['id', 'city', 'country', 'hotel_images',
                  'hotel_name', 'get_avg_rating', 'get_count_rating']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_rating(self, obj):
        return obj.get_count_rating()

class ImagesHotelSerializers(serializers.ModelSerializer):
    class Meta:
        model = ImagesHotel
        fields = ['id', 'image']

class RoomSerializers(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = ['id', 'room_number', 'room_type', 'room_status', 'room_image', 'price']

class ImagesRoomSerializers(serializers.ModelSerializer):
    class Meta:
        model = ImagesRoom
        fields = '__all__'

class ReviewSerializers(serializers.ModelSerializer):
    user = UserProfileSerializers()

    class Meta:
        model = Review
        fields = ['id', 'user', 'comment', 'stars']

class BookingHotelSerializers(serializers.ModelSerializer):
    class Meta:
        model = BookingHotel
        fields = '__all__'


class HotelDetailSerializers(serializers.ModelSerializer):
    country = CountrySerializers()
    city = CitySerializers()
    owner = UserProfileSerializers()
    service = ServiceSerializers(many=True)
    images_hotel = ImagesHotelSerializers(read_only=True, many=True)
    rooms = RoomSerializers(read_only=True, many=True)
    reviews = ReviewSerializers(read_only=True, many=True)
    get_avg_rating = serializers.SerializerMethodField()
    get_count_rating = serializers.SerializerMethodField()


    class Meta:
        model = Hotel
        fields = ['id', 'city', 'country', 'hotel_images', 'hotel_name', 'get_avg_rating',
                  'get_count_rating', 'address',
                  'service', 'description', 'owner', 'images_hotel', 'rooms', 'reviews']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_rating(self, obj):
        return obj.get_count_rating()




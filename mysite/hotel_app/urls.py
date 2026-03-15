from .views import (UserProfileViewSet, CountryViewSet, CityViewSet,
                    ServiceViewSet, HotelDetailViewSet, HotelListViewSet, ImagesHotelViewSet, RoomViewSet,
                    ImagesRoomViewSet, ReviewViewSet, BookingHotelViewSet, RegisterView, CustomLoginView, LogoutView)
from rest_framework import routers
from django.urls import path, include

router = routers.DefaultRouter()


router.register(r'user_profile', UserProfileViewSet, basename='user_profile')
router.register(r'country', CountryViewSet, basename='country')
router.register(r'city', CityViewSet, basename='city')
router.register(r'service', ServiceViewSet, basename='service')
router.register(r'images_hotel', ImagesHotelViewSet, basename='images_hotel')
router.register(r'room', RoomViewSet, basename='room')
router.register(r'room_images', ImagesRoomViewSet, basename='images_room')
router.register(r'review', ReviewViewSet, basename='review')
router.register(r'booking_hotel', BookingHotelViewSet, basename='booking-hotel')


urlpatterns = [
    path('', include(router.urls)),

    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),

    path('hotel/', HotelListViewSet.as_view(), name='hotel-list'),
    path('hotel/<int:pk>/', HotelDetailViewSet.as_view(), name='hotel-detail')
]





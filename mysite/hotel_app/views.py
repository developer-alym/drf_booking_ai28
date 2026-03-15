from .serializers import (UserProfileSerializers, CountrySerializers, CitySerializers,
                          ServiceSerializers, HotelListSerializers, HotelDetailSerializers, ImagesHotelSerializers,
                          RoomSerializers, ImagesRoomSerializers, ReviewSerializers, BookingHotelSerializers,
                          LoginSerializer, RegisterSerializer)

from .models import (UserProfile, Country, City, Service,
                     Hotel, ImagesHotel, Room, ImagesRoom, Review, BookingHotel)
from rest_framework import viewsets, generics, status, permissions
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .filters import HotelFilter, RoomFilter
from .pagination import HotelPagination, RoomPagination

from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken

from .permissions import CheckReviewOwner, CheckOwner

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class CustomLoginView(TokenObtainPairView):
    serializer_class = LoginSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        try:
            serializer.is_valid(raise_exception=True)
        except Exception:
            return Response({"detail": "Неверные учетные данные"}, status=status.HTTP_401_UNAUTHORIZED)

        user = serializer.validated_data
        return Response(serializer.data, status=status.HTTP_200_OK)


class LogoutView(generics.GenericAPIView):
    def post(self, request, *args, **kwargs):
        try:
            refresh_token = request.data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response(status=status.HTTP_205_RESET_CONTENT)
        except Exception:
            return Response(status=status.HTTP_400_BAD_REQUEST)


class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class CountryViewSet(viewsets.ModelViewSet):
    queryset = Country.objects.all()
    serializer_class = CountrySerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class CityViewSet(viewsets.ModelViewSet):
    queryset = City.objects.all()
    serializer_class = CitySerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class ServiceViewSet(viewsets.ModelViewSet):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class HotelListViewSet(generics.ListCreateAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelListSerializers
    filter_backends = [DjangoFilterBackend, SearchFilter]
    search_fields = ['hotel_name']
    filterset_class = HotelFilter
    pagination_class = HotelPagination
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class HotelDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelDetailSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, CheckOwner]
    

class ImagesHotelViewSet(viewsets.ModelViewSet):
    queryset = ImagesHotel.objects.all()
    serializer_class = ImagesHotelSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class RoomViewSet(viewsets.ModelViewSet):
    queryset = Room.objects.all()
    serializer_class = RoomSerializers
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    ordering_fields = ['price']
    filterset_class = RoomFilter
    pagination_class = RoomPagination
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class ImagesRoomViewSet(viewsets.ModelViewSet):
    queryset = ImagesRoom.objects.all()
    serializer_class = ImagesRoomSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, CheckReviewOwner]

class BookingHotelViewSet(viewsets.ModelViewSet):
    queryset = BookingHotel.objects.all()
    serializer_class = BookingHotelSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
















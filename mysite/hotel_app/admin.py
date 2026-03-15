from django.contrib import admin
from .models import (UserProfile, Country, City, Service,
                     Hotel, ImagesHotel, Room, ImagesRoom, Review, BookingHotel)
from modeltranslation.admin import TranslationAdmin


class ImagesHotelInline(admin.TabularInline):
    model = ImagesHotel
    extra = 1

class HotelAdmin(admin.ModelAdmin):
    inlines = [ImagesHotelInline]

class ImagesRoomInline(admin.TabularInline):
    model = ImagesRoom
    extra = 1

class RoomAdmin(admin.ModelAdmin):
    inlines = [ImagesRoomInline]

admin.site.register(UserProfile)
admin.site.register(Hotel, HotelAdmin)
admin.site.register(Room, RoomAdmin)
admin.site.register(Review)
admin.site.register(BookingHotel)


@admin.register(Country, City, Service)
class AllAdmin(TranslationAdmin):
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


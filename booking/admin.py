from django.contrib import admin
from .models import User, Turf, Slot

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'role', 'email')

@admin.register(Turf)
class TurfAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'manager')

@admin.register(Slot)
class SlotAdmin(admin.ModelAdmin):
    list_display = ('turf', 'start_time', 'end_time', 'is_booked', 'booked_by')

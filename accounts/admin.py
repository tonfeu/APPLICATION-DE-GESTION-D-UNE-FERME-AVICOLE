from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import Profile, Farm, Role
# Register your models here.


admin.site.register(Profile)
admin.site.register(Farm)
# admin.site.register(User)



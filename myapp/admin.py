from django.contrib import admin
from .models import *

@admin.register(menu)
class menuAdmin(admin.ModelAdmin):
    list_display = ['nomi', 'turi', 'sana', 'rasm']
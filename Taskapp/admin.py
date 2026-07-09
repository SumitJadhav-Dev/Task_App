
from django.contrib import admin
from .models import Tasklist

# Register your models here.
@admin.register(Tasklist)
class Tasklistadmin(admin.ModelAdmin):
    list_display = ['title','description']
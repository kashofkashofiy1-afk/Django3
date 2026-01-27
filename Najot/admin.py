from django.contrib import admin
from .models import Group, Student

@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'group', 'phone')
    list_filter = ('group',)
    search_fields = ('full_name', 'phone')

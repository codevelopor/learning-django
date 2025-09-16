from django.contrib import admin
from .models import Project,Stack

# Register your models here.

class ProjectAdmin(admin.ModelAdmin):
    list_display=('id','name')
    #exclude=('date_created',)
    fields=('name','stack')

class StackAdmin(admin.ModelAdmin):
    list_display=('id','name')
    

admin.site.register(Project,ProjectAdmin)
admin.site.register(Stack,StackAdmin)

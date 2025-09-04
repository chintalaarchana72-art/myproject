from django.contrib import admin
from myapp.models import mymodel

# Register your models here.
# admin.site.register(mymodel)

class ProjectAppAdmin(admin.ModelAdmin):
    list_display = ('firstname','lastname')
    
admin.site.register(mymodel,ProjectAppAdmin)

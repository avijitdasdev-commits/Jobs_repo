from django.contrib import admin

from testapp.models import Hydjobs,Bangjobs,Punejobs

# Register your models here.
class HydjobsAdmin(admin.ModelAdmin):
    list_display = ['date','company','title','eligibility','address','email','phoneno']
admin.site.register(Hydjobs, HydjobsAdmin) # fun of model and fun of admin
class BangjobsAdmin(admin.ModelAdmin):
    list_display = ['date','company','title','eligibility','address','email','phoneno']
admin.site.register(Bangjobs, BangjobsAdmin)
class PunejobsAdmin(admin.ModelAdmin):
    list_display = ['date','company','title','eligibility','address','email','phoneno']
admin.site.register(Punejobs, PunejobsAdmin)



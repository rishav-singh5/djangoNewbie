from django.contrib import admin
from django.urls import path, include

admin.site.site_header = "Rishav Ice Creams Admin"
admin.site.site_title = "Rishav Ice Creams Admin Portal"
admin.site.index_title = "Welcome to Rishav Ice Creams"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('home.urls')),
]

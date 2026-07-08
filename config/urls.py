from django.contrib import admin
from django.urls import path
from tasks.views import task_list, home  # home ko bhi import karo

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/tasks/', task_list, name='task_list'),
    path('', home, name='home'),  # Yeh tumhara main home page ban gaya!
]
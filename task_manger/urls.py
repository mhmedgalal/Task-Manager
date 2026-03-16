
from django.contrib import admin
from django.urls import path, include
from tasks.views import CustomLoginView,home

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('',home,name='home'),
    path('tasks/', include('tasks.urls')),
]

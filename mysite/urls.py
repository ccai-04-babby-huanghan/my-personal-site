# mysite/urls.py
from django.contrib import admin
from django.urls import path, include  # ← 确保导入 include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('home.urls')),  # ← 主页路由
]
from django.contrib import admin
from django.urls import path, include
from accounts.views import login_view, dashboard_view, logout_view
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/login/', login_view, name='login'),
    path('accounts/logout/', logout_view, name='logout'),
    path('', dashboard_view, name='dashboard'),
    path('school/', include('school.urls')),
    path('pedagogy/', include('pedagogy.urls')),
    path('finance/', include('finance.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


from django.contrib import admin
from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from base.views import home, profile, detail, products, register_page, login_page
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home_url'),
    path('panel/', profile),
    path('detail/<int:pk>/', detail, name='detail_url'),
    path('products/', products),
    path('register/', register_page, name='register_url'),
    path('login/', login_page, name= 'login_url')
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
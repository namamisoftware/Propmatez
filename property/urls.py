
# from django.contrib import admin
# from django.urls import path, include
# from django.conf import settings
# from django.conf.urls.static import static

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('dashboard/', include('pro.dash_urls')),  
#     path('main/', include('pro.urls')),   
  
  


#     path('api/', include('pro.urls')),
#     path("chaining/", include("smart_selects.urls")),  
# ]

# # ✅ Serve media files during development
# if settings.DEBUG:
#     urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.http import HttpResponse

urlpatterns = [
    # ⭐ Home URL


    path('admin/', admin.site.urls),

    # Dashboard URLs (HTML)
    path('dashboard/', include('pro.dash_urls')),

    # Normal HTML views
    path('main/', include('pro.urls')),

    # ALL APIs
    path('api/', include('pro.api_urls')),

    path("chaining/", include("smart_selects.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

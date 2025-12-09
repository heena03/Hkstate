# core/urls.py
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from main import views
from main.views import delete_client
from rest_framework import routers
from main.api import ProjectViewSet, ClientViewSet, ContactViewSet, SubscriberViewSet

# DRF router for API
router = routers.DefaultRouter()
router.register(r'projects', ProjectViewSet, basename='project')
router.register(r'clients', ClientViewSet, basename='client')
router.register(r'contacts', ContactViewSet, basename='contact')
router.register(r'subscribers', SubscriberViewSet, basename='subscriber')

urlpatterns = [
    # Remove Django default admin if you don't need it:
    # path('admin/', admin.site.urls),  # Optional, keep if you still want default Django admin

    # Custom admin panel
    path('admin-panel/', views.admin_panel, name='admin_panel'),
    path('admin-panel/projects/', views.list_projects, name='list_projects'),
    path('admin-panel/add-project/', views.add_project, name='add_project'),
    path('admin-panel/clients/', views.list_clients, name='list_clients'),
    path('delete-client/<int:client_id>/', delete_client, name='delete-client'),
    path('admin-panel/add-client/', views.add_client, name='add_client'),
    path('admin-panel/contacts/', views.list_contacts, name='list_contacts'),
    path('admin-panel/subscribers/', views.list_subscribers, name='list_subscribers'),

    # Home page
    path('', views.home, name='home'),

    # API routes
    path('api/', include(router.urls)),
]

# Serve media and static files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])

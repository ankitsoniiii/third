from django.urls import path, include
from myapp.views import BlogsViewSet
from . import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'blogs', BlogsViewSet)
urlpatterns = [
    path('', include(router.urls)),
]
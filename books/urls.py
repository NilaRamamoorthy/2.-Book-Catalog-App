from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'books', views.BookViewSet)

urlpatterns = [
    path('', views.book_list, name='book_list'),
    path('api/', include(router.urls)),
]

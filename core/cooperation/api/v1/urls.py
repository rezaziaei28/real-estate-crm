from rest_framework.routers import DefaultRouter

from .views import CooperationRequestViewSet

router = DefaultRouter()
router.register('', CooperationRequestViewSet, basename='cooperation')

urlpatterns = router.urls

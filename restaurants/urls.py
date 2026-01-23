from rest_framework.routers import DefaultRouter
from .views import RestaurantViewSet, MenuViewSet, ProductViewSet

router = DefaultRouter()
router.register(r'restaurants', RestaurantViewSet)
router.register(r'menus', MenuViewSet)
router.register(r'products', ProductViewSet)

urlpatterns = router.urls
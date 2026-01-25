from rest_framework.viewsets import ModelViewSet
from .models import Restaurant, Menu, Product
from .serializers import RestaurantSerializer, MenuSerializer, ProductSerializer
from rest_framework.permissions import IsAuthenticatedOrReadOnly


class RestaurantViewSet(ModelViewSet):
    queryset = Restaurant.objects.all()
    serializer_class = RestaurantSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        queryset = super().get_queryset()
        queryset = queryset.filter(is_active=True)

        restaurant_id = self.request.query_params.get('id')
        if restaurant_id:
            queryset = queryset.filter(id=restaurant_id)

        return queryset


class MenuViewSet(ModelViewSet):
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        queryset = super().get_queryset()
        queryset = queryset.filter(is_active=True)

        restaurant_id = self.request.query_params.get('restaurant')
        if restaurant_id:
            queryset = queryset.filter(restaurant_id=restaurant_id)

        return queryset

class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        queryset = super().get_queryset()
        queryset = queryset.filter(available=True)

        menu_id = self.request.query_params.get('menu')
        restaurant_id = self.request.query_params.get('restaurant')

        if menu_id:
            queryset = queryset.filter(menu_id=menu_id)
        if restaurant_id:
            queryset = queryset.filter(menu__restaurant_id=restaurant_id)

        return queryset

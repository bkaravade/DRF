import django_filters
from .models import Emp


class EmpFilter(django_filters.FilterSet):
    position = django_filters.CharFilter(field_name="position", lookup_expr='iexact')
    name = django_filters.CharFilter(field_name="name", lookup_expr='icontains')
    department = django_filters.CharFilter(field_name="department", lookup_expr='iexact')
    class Meta:
        model = Emp
        fields = ['position', 'name', 'department']
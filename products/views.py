from django.views.generic import ListView, DetailView
from .models import Category, Product

class IndexView(ListView):
    model = Category
    template_name = 'products/index.html'
    context_object_name = 'categories'

    def get_queryset(self):
        # Только корневые категории (без родителя)
        return Category.objects.filter(parent__isnull=True)

class CategoryDetailView(DetailView):
    model = Category
    template_name = 'products/category_detail.html'
    context_object_name = 'category'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['subcategories'] = self.object.children.all()
        context['products'] = self.object.products.filter(is_available=True)
        return context

class ProductDetailView(DetailView):
    model = Product
    template_name = 'products/product_detail.html'
    context_object_name = 'product'
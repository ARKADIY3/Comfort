from .models import Category

def categories_processor(request):
    return {
        'root_categories': Category.objects.filter(parent__isnull=True)
    }
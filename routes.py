from django.urls import path
from .views import BulkProductCreate, BulkProductUpdate, BulkProductDelete

urlpatterns = [
    path('products/bulk-create/', BulkProductCreate.as_view()),
    path('products/bulk-update/', BulkProductUpdate.as_view()),
    path('products/bulk-delete/', BulkProductDelete.as_view()),
]

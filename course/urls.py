from django.urls import path
from .views import (
    CatagoryDeleteView,
    CatagoryDetailView,
    CatagoryListView,
    CatagorySDeleteView,
    CatagoryUpdateView,
    addcat,
)
urlpatterns = [
    path('', CatagoryListView.as_view(), name='catagorylist'),
    path('Add/', addcat, name='catagoryadd'),
    path('Show/<int:id>', CatagoryDetailView.as_view(), name='showcatagory'),
    path('Update/<int:id>', CatagoryUpdateView.as_view(), name='catagoryupdate'),
    path('Delete/<int:id>', CatagoryDeleteView.as_view(), name='catagorydelete'),
    path('SDelete/<int:id>', CatagorySDeleteView.as_view(), name='StrCatagorydelete'),
]

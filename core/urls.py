from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add-farmer/', views.add_farmer, name='add_farmer'),
    path('add-entry/', views.add_milk_entry, name='add_entry'),
    path('farmer/<int:farmer_id>/', views.farmer_detail, name='farmer_detail'),
    path('ten-day-summary/', views.ten_day_summary, name='ten_day_summary'),
    path('edit-farmer/<int:farmer_id>/', views.edit_farmer, name='edit_farmer'),
    path('edit-entry/<int:entry_id>/', views.edit_milk_entry, name='edit_entry'),
    path('delete-entry/<int:id>',views.delete_milk_entry,name='delete-entry'),
    path('delete-farmer/<int:id>',views.delete_farmer,name='delete-farmer'),
    path('farmer-details/',views.Farmer_details,name='farmer_details'),
    path('search-serial/', views.search_by_serial, name='search_by_serial'),
]
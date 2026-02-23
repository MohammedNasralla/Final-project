from django.urls import path
from . import views

urlpatterns = [
    # Public pages
    path('', views.home, name='home'),
    path('books/', views.book_list, name='book_list'),
    path('books/<slug:slug>/', views.book_detail, name='book_detail'),
    path('authors/', views.author_list, name='author_list'),
    path('authors/<int:pk>/', views.author_detail, name='author_detail'),
    path('categories/', views.category_list, name='category_list'),
    path('contact/', views.contact, name='contact'),
    path('about/', views.about, name='about'),

    # Authentication
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Student / Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),
    path('dashboard/edit/', views.edit_profile, name='edit_profile'),
    path('dashboard/history/', views.borrowing_history, name='borrowing_history'),

    # Book actions
    path('books/<int:pk>/borrow/', views.borrow_book, name='borrow_book'),
    path('borrowings/<int:pk>/return/', views.return_book, name='return_book'),
    path('books/<int:pk>/review/', views.add_review, name='add_review'),
]

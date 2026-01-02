from django.urls import path
from . import views

urlpatterns = [
    # Dashboard
    path('dashboard/', views.finance_dashboard, name='finance_dashboard'),
    
    # Factures
    path('invoices/', views.invoice_list, name='invoice_list'),
    path('invoices/create/', views.invoice_create, name='invoice_create'),
    path('invoices/<int:pk>/update/', views.invoice_update, name='invoice_update'),
    path('invoices/<int:pk>/delete/', views.invoice_delete, name='invoice_delete'),
    
    # Paiements
    path('payments/', views.payment_list, name='payment_list'),
    path('payments/create/', views.payment_create, name='payment_create'),
    path('payments/create/<int:invoice_pk>/', views.payment_create, name='payment_create_for_invoice'),
]

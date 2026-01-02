from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Invoice, Payment
from .forms import InvoiceForm, PaymentForm
from django.db.models import Sum, Count
from django.utils import timezone
from datetime import timedelta

# --- Tableau de Bord Financier ---

@login_required
def finance_dashboard(request):
    # Calcul des KPI
    now = timezone.now()
    start_of_month = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    
    total_invoiced = Invoice.objects.aggregate(Sum('amount'))['amount__sum'] or 0
    total_paid = Payment.objects.aggregate(Sum('amount_paid'))['amount_paid__sum'] or 0
    total_unpaid = total_invoiced - total_paid
    
    payments_this_month = Payment.objects.filter(payment_date__gte=start_of_month).aggregate(Sum('amount_paid'))['amount_paid__sum'] or 0
    
    # Données pour les graphiques
    payment_methods = Payment.objects.values('payment_method').annotate(total=Sum('amount_paid'))
    
    # Évolution des paiements sur les 6 derniers mois
    monthly_evolution = []
    for i in range(5, -1, -1):
        month_date = now - timedelta(days=i*30)
        m_start = month_date.replace(day=1)
        m_end = (m_start + timedelta(days=32)).replace(day=1)
        amount = Payment.objects.filter(payment_date__gte=m_start, payment_date__lt=m_end).aggregate(Sum('amount_paid'))['amount_paid__sum'] or 0
        monthly_evolution.append({
            'month': m_start.strftime('%b'),
            'amount': float(amount)
        })

    context = {
        'total_invoiced': total_invoiced,
        'total_paid': total_paid,
        'total_unpaid': total_unpaid,
        'payments_this_month': payments_this_month,
        'payment_methods': payment_methods,
        'monthly_evolution': monthly_evolution,
    }
    return render(request, 'finance/dashboard.html', context)

# --- Gestion des Factures ---

@login_required
def invoice_list(request):
    invoices = Invoice.objects.all().order_by('-created_at')
    total_due = Invoice.objects.filter(is_paid=False).aggregate(Sum('amount'))['amount__sum'] or 0
    return render(request, 'finance/invoice_list.html', {
        'invoices': invoices,
        'total_due': total_due
    })

@login_required
def invoice_create(request):
    if request.method == 'POST':
        form = InvoiceForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "La facture a été générée avec succès.")
            return redirect('invoice_list')
    else:
        form = InvoiceForm()
    return render(request, 'finance/invoice_form.html', {'form': form, 'title': 'Générer une facture'})

@login_required
def invoice_update(request, pk):
    invoice = get_object_or_404(Invoice, pk=pk)
    if request.method == 'POST':
        form = InvoiceForm(request.POST, instance=invoice)
        if form.is_valid():
            form.save()
            messages.success(request, "La facture a été mise à jour.")
            return redirect('invoice_list')
    else:
        form = InvoiceForm(instance=invoice)
    return render(request, 'finance/invoice_form.html', {'form': form, 'title': 'Modifier la facture'})

@login_required
def invoice_delete(request, pk):
    invoice = get_object_or_404(Invoice, pk=pk)
    if request.method == 'POST':
        invoice.delete()
        messages.success(request, "La facture a été supprimée.")
        return redirect('invoice_list')
    return render(request, 'finance/invoice_confirm_delete.html', {'invoice': invoice})

# --- Gestion des Paiements ---

@login_required
def payment_list(request):
    payments = Payment.objects.all().order_by('-payment_date')
    return render(request, 'finance/payment_list.html', {'payments': payments})

@login_required
def payment_create(request, invoice_pk=None):
    initial_data = {}
    if invoice_pk:
        invoice = get_object_or_404(Invoice, pk=invoice_pk)
        initial_data['invoice'] = invoice
        initial_data['amount_paid'] = invoice.amount

    if request.method == 'POST':
        form = PaymentForm(request.POST)
        if form.is_valid():
            payment = form.save()
            # Marquer la facture comme payée si le montant est suffisant
            invoice = payment.invoice
            total_paid = invoice.payments.aggregate(Sum('amount_paid'))['amount_paid__sum'] or 0
            if total_paid >= invoice.amount:
                invoice.is_paid = True
                invoice.save()
            
            messages.success(request, "Le paiement a été enregistré.")
            return redirect('invoice_list')
    else:
        form = PaymentForm(initial=initial_data)
    
    return render(request, 'finance/payment_form.html', {'form': form, 'title': 'Enregistrer un paiement'})

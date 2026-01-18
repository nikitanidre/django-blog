from django.shortcuts import render
from django.conf import settings
import razorpay

def subscription_page(request):
    return render(request, 'subscriptions.html')


def payment_page(request, amount):
    client = razorpay.Client(
        auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
    )

    order = client.order.create({
        'amount': amount * 100,
        'currency': 'INR',
        'payment_capture': 1
    })

    context = {
        'amount': amount,
        'order_id': order['id'],
        'razorpay_key': settings.RAZORPAY_KEY_ID
    }
    return render(request, 'payment.html', context)


def payment_success(request):
    return render(request, 'success.html')

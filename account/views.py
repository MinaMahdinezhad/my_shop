from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404, redirect
from orders.models import Order
from .models import *
from .forms import *
from django.shortcuts import render
from django.contrib.auth import authenticate, login , logout
from django.contrib.auth.decorators import login_required


# def user_login(request):
#     if request.method == "POST":
#         form = LoginForm(request.POST)
#         if form.is_valid():
#             cd = form.cleaned_data
#             user = authenticate(request, username=cd['username'], password=cd['password'])
#             if user is not None:
#                 if user.is_active:
#                     login(request, user)
#                     return redirect('profile.html')
#                 else:
#                     return HttpResponse("your account is disabled")
#             else:
#                 return HttpResponse("you are not logged in")
#     else:
#         form = LoginForm()
#     return render (request, 'forms/login.html', {'form':form})

@login_required
def profile(request):
    user = request.user
    orders = Order.objects.filter(buyer=user)

    return render(request, 'profile.html', {
        'user': user,
        'orders': orders
    })

def cancel_order(request, order_id):
    order = get_object_or_404(Order, id=order_id, buyer=request.user)

    if order.paid:  # اگر پرداخت شده باشه
        return redirect('/account/profile/?error=paid')  # نمی‌ذاره حذف بشه
    else:
        order.status = 'canceled'
        order.save()
        return redirect('/account/profile/?success=canceled')


# def log_out(request):
#     logout(request)
#     return redirect(request.META.get('HTTP_REFERER'))
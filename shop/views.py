from django.contrib.admin.templatetags.admin_list import results
from django.shortcuts import render, get_object_or_404, redirect
from .models import *
from  .forms import *
from cart.cart import Cart
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.views.decorators.http import require_POST
from django.contrib.postgres.search import TrigramSimilarity


# Create your views here.
def index(request):
    return render(request, 'shop/index.html')


def product_list(request, category_slug=None):
    category = None
    categories = Category.objects.all()
    products = Product.objects.all()
    paginator = Paginator(products, 1)
    page_number = request.GET.get('page', 1)
    try:
        products = paginator.page(page_number)
    except EmptyPage:
        products = paginator.page(paginator.num_pages)
    except PageNotAnInteger:
        products = paginator.page(1)

    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)

    context = {
        'category': category,
        'categories': categories,
        'products': products
    }
    print('cart:', request.session.get('cart'))
    return render(request, 'shop/list.html', context)


def product_detail(request, id, slug):
    product = get_object_or_404(Product, slug=slug, id=id)
    comments = product.comments.all()
    form = CommentForm()
    cart = Cart(request)

    try:
        cart_quantity = cart.cart[str(id)]['quantity']
        count = product.inventory == cart_quantity
    except KeyError:
        count = False

    context = {
        'count': count,
        'cart': cart,
        'product': product,
        'form' : form,
        'comments' : comments
    }
    return render(request, 'shop/detail.html', context)

# Create your views here.
def ticket(request):
    if request.method == "POST":
        form = TicketForm(request.POST)
        if form.is_valid():
            ticket_obj = Ticket.objects.create()
            cd = form.cleaned_data
            ticket_obj.message = cd['message']
            ticket_obj.name = cd['name']
            ticket_obj.email = cd['email']
            ticket_obj.phone = cd['phone']
            ticket_obj.subject = cd['subject']
            ticket_obj.save()
            return redirect("shop:index")
    else:
        form = TicketForm()
    return render(request, "forms/ticket.html", {'form':form})


@require_POST
def product_comment(request, id, slug):
    product = get_object_or_404(Product, slug=slug, id=id)
    comment = None
    form = CommentForm(data=request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.product = product
        comment.save()
    context = {
        'product' : product,
        'form' : form,
        'comment' : comment,
    }
    return render(request, "forms/comment.html", context)


def product_search(request):
    query=None
    results = []
    if 'query' in request.GET:
        form = SearchForm(data=request.GET)
        if form.is_valid():
            query=form.cleaned_data['query']
            results1 = Product.objects.annotate(similarity=TrigramSimilarity('name', query)).filter(similarity__gt=0.1)
            results2 = Product.objects.annotate(similarity=TrigramSimilarity('description', query)).filter(similarity__gt=0.1)
            results = (results1 | results2).order_by('-similarity')
    context = {
        'query': query,
        'results': results,
    }
    return render(request, 'shop/search.html', context)
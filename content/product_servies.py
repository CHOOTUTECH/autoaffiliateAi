from .models import GeneratedContent, Product

def List_Product(request):
    data = Product.objects.all()
    return data

def get_content(request):
    content = GeneratedContent.objects.all()
    return content

# Additional product management functions can be added here, such as adding, editing, or deleting products.
def Create_Product(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        affiliate_url = request.POST.get('affiliate_url')
        description = request.POST.get('description')

        product = Product.objects.create(
            name=name,
            affiliate_url=affiliate_url,
            description=description
        )
        return product

def Update_Product(request, product_id):
    pass

def Delete_Product(request, product_id):
    if request.method == 'POST':
        product = Product.objects.get(id=product_id)
        product.delete()
        


# Total product management functions:
# - List_Product: Retrieves a list of all products.
def Total_Product_Management(request):
    total_products = Product.objects.count()
    return total_products
import os
from django.shortcuts import render
from .product_servies import List_Product, Total_Product_Management, get_content, Create_Product, Delete_Product
import google.generativeai as genai
from .models import GeneratedContent, Product
from django.http import JsonResponse
def home(request):
    return render(request, 'landing_page_affiliate_pro_ai/code.html')



def content_generator(request):
    product_list = List_Product(request)
    content = get_content(request)  # Example content retrieval
    context = {
        'product_list': product_list,
        'content_list': content
    }   
    return render(request, 'content_generator_affiliate_pro_ai/code.html', context)



# Model product list functions
def manage_products(request):
    product_list = List_Product(request)
    if request.method == 'POST':
        Create_Product(request)
        product_list = List_Product(request)  # Refresh the product list after adding a new product
    total_products = Total_Product_Management(request)
        
    context = {
        'product_list': product_list,
        'total_products': total_products
    }
    return render(request, 'manage_products_affiliate_pro_ai/code.html',context)

#



# Gemini API Key
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")

from django.http import JsonResponse

def generate_content(request):

    if request.method == "POST":

        product_id = request.POST.get("product_id")
        content_type = request.POST.get("content_type")
        prompt = request.POST.get("prompt")

        product = request.POST.get("product_id")

        if product_id:
            product = Product.objects.get(id=product_id)

        full_prompt = f"""
You are an expert affiliate marketer and SEO content writer.

CONTENT TYPE: {content_type}

PRODUCT NAME:
{product.name if product else 'Unknown Product'}

AFFILIATE URL:
{product.affiliate_url if product else ''}

USER REQUEST:
{prompt}

TASK:

1. Analyze the product from the affiliate URL.
2. Identify:
   - Product Name
   - Main Benefits
   - Key Features
   - Target Audience
   - Unique Selling Points

3. Generate:
   - Catchy Headline
   - SEO Optimized Description
   - Benefits List
   - Features List
   - Call To Action
   - Pinterest Pin Title
   - Pinterest Pin Description
   - Social Media Caption

4. If images are available on the product page:
   - Include image URLs.
   - Suggest how the images should be used in the content.

5. Add affiliate disclosure where appropriate.

Return the content in clean Markdown format.
"""
        try:

            response = model.generate_content(full_prompt)

            generated_text = response.text

            GeneratedContent.objects.create(
                user=request.user,
                product=product,
                content_type=content_type,
                prompt=prompt,
                generated_text=generated_text
            )

            return JsonResponse({
                "success": True,
                "content": generated_text
            })

        except Exception as e:

            return JsonResponse({
                "success": False,
                "error": str(e)
            })

    return JsonResponse({
        "success": False,
        "error": "Invalid request"
    })
# content history view
def content_history(request):

    contents = GeneratedContent.objects.filter(
        user=request.user
    ).order_by("-created_at")

    return render(
        request,
        "content_history_affiliate_pro_ai/code.html",
        {
            "contents": contents
        }
    )
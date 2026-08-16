from core.response import Response
from products.models import Product
from core.forms import Form
from core.fields import CharField, IntegerField

class ProductForm(Form):
    name = CharField(max_length=150, null=False)
    price = IntegerField(null=False)

def product_list_view(request):
    products = Product.objects.all()
    
    rows = ""
    for p in products:
        rows += f"""
        <tr>
            <td style="padding: 10px; border-bottom: 1px solid #333;">{p.id}</td>
            <td style="padding: 10px; border-bottom: 1px solid #333;">{p.name}</td>
            <td style="padding: 10px; border-bottom: 1px solid #333;">{p.price} AZN</td>
            <td style="padding: 10px; border-bottom: 1px solid #333;">
                <form action="/products/delete/{p.id}/" method="POST" style="margin: 0;">
                    <button type="submit" style="background: #ef4444; color: white; padding: 5px 10px; width: auto; margin: 0; font-size: 14px;">Sil</button>
                </form>
            </td>
        </tr>
        """
        
    with open("templates/products.html", "r", encoding="utf-8") as f:
        content = f.read()
        
    content = content.replace("{{ products_table_rows }}", rows)
    return Response(content=content)


def product_add_view(request):
    if request.method == "POST":
        form = ProductForm(request.POST)
        
        if form.is_valid():
            Product.objects.create(
                name=form.cleaned_data['name'],
                price=int(form.cleaned_data['price'])
            )
            return Response(status_code=302, headers={"Location": "/products/"})
        else:
            error_html = """
            <!DOCTYPE html>
            <html lang="az">
            <head>
                <meta charset="UTF-8">
                <title>Xəta</title>
            </head>
            <body style='background-color:#121212; color:white; padding:40px; font-family:sans-serif;'>
                <h2 style='color:#ef4444;'>Məhsul Əlavə Etmə Xətası!</h2>
                <ul>
            """
            
            for field, err in form.errors.items():
                error_html += f"<li><strong>{field}:</strong> {err}</li>"
                
            error_html += """
                </ul>
                <br>
                <a href='/products/' style='color:#60a5fa;'>&larr; Geri qayıt</a>
            </body>
            </html>
            """
            
            return Response(content=error_html, status_code=400)
            
    return Response(status_code=302, headers={"Location": "/products/"})

def product_delete_view(request, id):
    if request.method == "POST":
        Product.objects.delete(id=id)
    return Response(status_code=302, headers={"Location": "/products/"})
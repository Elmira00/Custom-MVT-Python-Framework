from core.response import Response
from users.models import User
from core.forms import Form
from core.fields import CharField
class UserForm(Form):
    username = CharField(max_length=150, null=False)
    email = CharField(max_length=150, null=False)

def user_list_view(request):
    users = User.objects.all()
    
    rows = ""
    for u in users:
        rows += f"""
        <tr>
            <td style="padding: 10px; border-bottom: 1px solid #333;">{u.id}</td>
            <td style="padding: 10px; border-bottom: 1px solid #333;">{u.username}</td>
            <td style="padding: 10px; border-bottom: 1px solid #333;">{u.email}</td>
            <td style="padding: 10px; border-bottom: 1px solid #333;">
                <form action="/users/delete/{u.id}/" method="POST" style="margin: 0;">
                    <button type="submit" style="background: #ef4444; color: white; padding: 5px 10px; width: auto; margin: 0; font-size: 14px;">Sil</button>
                </form>
            </td>
        </tr>
        """
        
    with open("templates/users.html", "r", encoding="utf-8") as f:
        content = f.read()
        
    content = content.replace("{{ users_table_rows }}", rows)
    return Response(content=content)

def user_add_view(request):
    if request.method == "POST":
        form = UserForm(request.POST)
        
        if form.is_valid():
            User.objects.create(
                username=form.cleaned_data['username'], 
                email=form.cleaned_data['email']
            )
            return Response(status_code=302, headers={"Location": "/users/"})
        else:
            error_html = """
            <!DOCTYPE html>
            <html lang="az">
            <head>
                <meta charset="UTF-8">
                <title>Xəta</title>
            </head>
            <body style='background-color:#121212; color:white; padding:40px; font-family:sans-serif;'>
                <h2 style='color:#ef4444;'>Forma Xətası!</h2>
                <ul>
            """
            
            for field, err in form.errors.items():
                error_html += f"<li><strong>{field}:</strong> {err}</li>"
                
            error_html += """
                </ul>
                <br>
                <a href='/users/' style='color:#60a5fa;'>&larr; Geri qayıt</a>
            </body>
            </html>
            """
            
            return Response(content=error_html, status_code=400)
            
    return Response(status_code=302, headers={"Location": "/users/"})

def user_delete_view(request, id):
    if request.method == "POST":
        User.objects.delete(id=id)
    return Response(status_code=302, headers={"Location": "/users/"})
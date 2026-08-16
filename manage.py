import sys
import getpass
import hashlib
from core.migrations import make_migrations, migrate

def create_admin():
    from core.database import Database
    db = Database()  
    
    print("--- Admin İstifadəçi Yaradılması ---")
    username = input("Username: ").strip()
    password = getpass.getpass("Password: ")
    confirm_password = getpass.getpass("Confirm password: ")
    
    if password != confirm_password:
        print("Xəta: Şifrələr eyni deyil!")
        return
        
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    
    try:
        conn = db.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO users (username, password, is_admin, is_active)
            VALUES (?, ?, 1, 1);
            """,
            (username, hashed_password)
        )
        conn.commit()
        conn.close()
        print(f"Uğurla admin yaradıldı: {username}")
    except Exception as e:
        print(f"Xəta baş verdi (Bəlkə bu username artıq mövcuddur?): {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("İstifadə qaydası: python manage.py [command]")
        print("Mövcud komandalar: makemigrations, migrate, createadmin, runserver")
        sys.exit(1)
        
    command = sys.argv[1]
    
    if command == "makemigrations":
        make_migrations()
    elif command == "migrate":
        migrate()
    elif command == "createadmin":
        create_admin()
    elif command == "runserver":
        port = 8000
        if len(sys.argv) > 2:
            try:
                port = int(sys.argv[2])
            except ValueError:
                print("Yanlış port nömrəsi, default 8000 istifadə olunur.")
        from core.server import run_server
        run_server(port)
    else:
        print(f"Naməlum komanda: {command}")
        print("Mövcud komandalar: makemigrations, migrate, createadmin, runserver")
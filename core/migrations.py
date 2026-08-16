
import os
import importlib
import inspect
from core.orm import Model
from core.database import Database

def get_models():
    models = []
    app_modules = ["users.models", "products.models"]
    
    for module_name in app_modules:
        try:
            module = importlib.import_module(module_name)
            for name, obj in inspect.getmembers(module, inspect.isclass):
                if issubclass(obj, Model) and obj is not Model:
                    models.append(obj)
        except ModuleNotFoundError:
            pass
    return models

def generate_create_table_sql(model_class):
    table_name = model_class._meta["table_name"]
    fields_sql = []
    
    for field_name, field_obj in model_class._fields.items():
        sql_type = field_obj.get_sql_type()
        constraints = []
        
        if field_obj.primary_key:
            constraints.append("PRIMARY KEY")
        if getattr(field_obj, "auto_increment", False):
            constraints.append("AUTOINCREMENT")
        if field_obj.unique:
            constraints.append("UNIQUE")
        if not field_obj.null and not field_obj.primary_key:
            constraints.append("NOT NULL")
            
        constraint_str = " ".join(constraints)
        line = f"    {field_name} {sql_type}"
        if constraint_str:
            line += f" {constraint_str}"
        fields_sql.append(line)
        
    fields_clause = ",\n".join(fields_sql)
    return f"CREATE TABLE IF NOT EXISTS {table_name} (\n{fields_clause}\n);"

def make_migrations():
    if not os.path.exists("migrations"):
        os.makedirs("migrations")
        
    models = get_models()
    operations = []
    
    for model in models:
        sql = generate_create_table_sql(model)
        operations.append(sql)
        
    filepath = os.path.join("migrations", "0001_initial.py")
    
    file_content = "operations = [\n"
    for sql in operations:
        file_content += f'    """\n{sql}\n    """,\n'
    file_content += "]\n"
    
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(file_content)
        
    print(f"Migration yaradıldı: {filepath}")

def migrate():
    db = Database()
    
    db.execute("""
        CREATE TABLE IF NOT EXISTS migration_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            migration_name VARCHAR(255) UNIQUE,
            applied_at DATETIME
        )
    """)
    
    rows = db.fetch_all("SELECT migration_name FROM migration_history")
    applied = {row["migration_name"] for row in rows}
    
    if not os.path.exists("migrations"):
        print("Heç bir migration tapılmadı. Əvvəlcə makemigrations işlədin.")
        return
        
    migration_files = sorted([f for f in os.listdir("migrations") if f.endswith(".py")])
    
    for filename in migration_files:
        if filename not in applied:
            print(f"Tətbiq edilir: {filename}...")
            module_path = f"migrations.{filename[:-3]}"
            if module_path in importlib.sys.modules:
                migration_module = importlib.reload(importlib.sys.modules[module_path])
            else:
                migration_module = importlib.import_module(module_path)
            
            for sql in migration_module.operations:
                db.execute(sql)
                
            db.execute(
                "INSERT INTO migration_history (migration_name, applied_at) VALUES (?, datetime('now'))",
                (filename,)
            )
            print(f"Uğurla tətbiq olundu: {filename}")
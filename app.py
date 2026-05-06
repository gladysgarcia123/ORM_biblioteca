from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Configuración de la base de datos
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///almacen.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Instanciamos SQLAlchemy
db = SQLAlchemy(app)

# ========== MODELO USER ==========
class User(db.Model):
    __tablename__ = "users"
    
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String, nullable=False)
    mail = db.Column(db.String, nullable=False, unique=True)
    
    def __repr__(self):
        return f"User('{self.id}', '{self.nombre}', '{self.mail}')"

# ========== 1. CREATE (Insertar) ==========
def insert_users():
    with app.app_context():
        # Creamos objetos Python
        user1 = User(nombre="Ana García", mail="ana@email.com")
        user2 = User(nombre="Juan Pérez", mail="juan@email.com")
        user3 = User(nombre="María López", mail="maria@email.com")
        user4 = User(nombre = "gladys", mail="gla@email.com")
        
        # Los añadimos a la sesión
        db.session.add(user1)
        db.session.add(user2)
        db.session.add(user3)
        db.session.add(user4)
        
        
        # Guardamos en BD
        db.session.commit()
        print('✅ Usuarios insertados exitosamente')

# ========== 2. READ (Consultar todos) ==========
def query_all_users():
    with app.app_context():
        # Todos los registros
        print("lista de usuarios")
        todos = User.query.all()
        for user in todos:
            print(user)

        # consultar que cumpla cierta condicion
        print("lista de registro filtrados")
        filtrados = User.query.filter(User.id >= 2).all()
        for user in filtrados:
            print(user)

        # consulta por un solo usuario
        print("obtener un solo registro ")
        user = User.query.filter(User.id >= 2).first()
        if user:
            print(user)
        else:
            print("usuario no encontrado")


# ========== 3. READ (Consultar uno por ID) ==========
def query_user_by_id(user_id):
    with app.app_context():
        # Un solo registro
        usuario = User.query.filter_by(id=user_id).first()
        
        if usuario:
            print(f"🔍 Usuario encontrado: {usuario}")
        else:
            print(f"⚠️ No existe usuario con ID {user_id}")
        return usuario

# ========== 4. UPDATE (Actualizar) ==========
def update_user(user_id):
    with app.app_context():
        print("actualizacion de un registro")
        user = User.query.filter_by(id=user_id).first()
        
        if user:
            user.nombre = "Ana Martínez"
            user.mail = "ana.martinez@email.com"
            
            db.session.commit()
            print(f'Usuario actualizado: {user}')
        else:
            print("Usuario no encontrado")

# ========== 5. DELETE (Eliminar) ==========
def delete_user(user_id):
    with app.app_context():
        print("eliminacion de registro")
        user = User.query.filter_by(id=user_id).first()
        
        if user:
            db.session.delete(user)
            db.session.commit()
            print("usuario eliminado correctamente")
        else:
            print("usuario no encontrado")

# ========== CREAR BASE DE DATOS ==========
def init_db():
    with app.app_context():
        db.create_all()
        print('📦 Tablas creadas exitosamente')

# ========== FLUJO COMPLETO ==========
if __name__ == "__main__":
    print("=" * 50)
    print("🚀 CRUD COMPLETO - MODELO USER")
    print("=" * 50)
    
    # 1. Crear tablas
    init_db()
    
    # 2. Insertar datos
    print("\n📝 INSERTANDO USUARIOS...")
    insert_users()
    
    # 3. Consultar todos
    print("\n📖 CONSULTANDO TODOS LOS USUARIOS...")
    query_all_users()
    
    # 4. Consultar uno específico
    print("\n🔎 CONSULTANDO USUARIO ID=1...")
    query_user_by_id(1)
    
    # 5. Actualizar usuario
    print("\n✏️ ACTUALIZANDO USUARIO ID=1...")
    update_user(1)
    
    # 6. Verificar actualización
    print("\n📖 VERIFICANDO ACTUALIZACIÓN...")
    query_all_users()
    
    # 7. Eliminar usuario
    print("\n🗑️ ELIMINANDO USUARIO ID=2...")
    delete_user(2)
    
    # 8. Resultado final
    print("\n📋 RESULTADO FINAL...")
    query_all_users()
    
    print("\n" + "=" * 50)
    print("✅ PRUEBAS CRUD COMPLETADAS")
    print("=" * 50)
    
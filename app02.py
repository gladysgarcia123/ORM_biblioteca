from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Configuración de la base de datos
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///blog.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Instanciamos SQLAlchemy
db = SQLAlchemy(app)

# ========== MODELO USER ==========
class User(db.Model):
    __tablename__ = "users"
    
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50), nullable=False)
    mail = db.Column(db.String(100), nullable=False, unique=True)
    
    posts = db.relationship('Post', back_populates='user',cascade="all, delete-orphan")

    def __repr__(self):
        return f"usuario: {self.nombre}, correo:{self.mail}"

# ========== MODELO POST ==========
class Post(db.Model):
    __tablename__ = "posts"
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    content = db.Column(db.Text, nullable=False)

    # llave foránea
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    
    # relación
    user = db.relationship('User', back_populates='posts')

    def __repr__(self):
        return f"Post: title:{self.title} user:{self.user.nombre}email:{self.user.email}"

# ========== CREAR BASE DE DATOS ==========
def init_db():
    with app.app_context():
        db.create_all()
        print('📦 Tablas creadas exitosamente')

# ========== INSERTAR DATOS ==========
def insert_data():
    with app.app_context():

        # usuarios
        user1 = User(nombre="Bruno Dias", mail="bruno@email.com")        
        user2 = User(nombre="Ricardo Taapia", mail="ricky@email.com")
        user3 = User(nombre="zacarias Flores", mail="zaca@email.com")

        # posts
        post1 = Post(title="primer post de bruno", content="primer publicacion de bruno", user=user1)
        post2 = Post(title="segundo post de bruno", content="segunda publicacion de bruno", user=user1)
        post3 = Post(title="primer post de ricardo", content="entrada de uno ricardo", user=user2)
        post4 = Post(title="primer post de zacarias", content="entrada de uno de zaca", user=user3)

        db.session.add_all([user1, user2, user3, post1, post2, post3, post4])
        db.session.commit()

        print("usuarios y posts insertados correctamente") 

def query_data():
    with app.app_context():
        print("listado de usuarios y sus publicacion")
        
        users = User.query.all()
        
        for user in users:
            print(user)
            for post in user.posts:
                print(f"   - {post.title}")

def update_post():
    #actualizar post
    print("actualizamos una publicacion")
    with app.app_context():
      
        post = Post.query.filter_by(id=3).first()
        
        if post:
            # modificar datos
            post.title = "titulo actualizado"
            post.content = "entrada actulizada de ricardo"
            
            # guardar cambios
            db.session.commit()
            
            print("entrada aclualizada exitosamente")
        else:
            print("post no encontrado")

def delete_post():
    with app.app_context():
        print("eliminando usuarios en cascadas")
        
        user = User.query.filter_by(id=1).first()
        
        if user:
            db.session.delete(user)
            db.session.commit()
            print("usuario eliminado")
        else:
            print("usuario no encontrado")
# ========== MAIN ==========
if __name__ == "__main__":
    #init_db()
    #insert_data()
    #update_post()
    query_data()
    delete_post()
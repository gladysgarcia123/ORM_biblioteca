from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import validates

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///biblioteca.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Tabla intermedia N:M
libro_genero = db.Table('libro_genero',
    db.Column('libro_id', db.Integer, db.ForeignKey('libro.id'), primary_key=True),
    db.Column('genero_id', db.Integer, db.ForeignKey('genero.id'), primary_key=True)
)

class Autor(db.Model):
    __tablename__ = 'autor'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    nacionalidad = db.Column(db.String(50), nullable=False)

    libros = db.relationship('Libro', backref='autor', cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Autor {self.nombre}>'

class Genero(db.Model):
    __tablename__ = 'genero'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50), unique=True, nullable=False)

    libros = db.relationship('Libro', secondary=libro_genero, back_populates='generos')

    def __repr__(self):
        return f'<Genero {self.nombre}>'

class Libro(db.Model):
    __tablename__ = 'libro'
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    anio = db.Column(db.Integer, nullable=False)

    autor_id = db.Column(db.Integer, db.ForeignKey('autor.id'), nullable=False)

    generos = db.relationship('Genero', secondary=libro_genero, back_populates='libros')

    @validates('titulo')
    def validate_titulo(self, key, titulo):
        if not titulo or len(titulo.strip()) == 0:
            raise ValueError("El título no puede estar vacío")
        return titulo

    def __repr__(self):
        return f'<Libro {self.titulo} ({self.anio})>'


# ---------- FUNCIONES ----------

def init_db():
    """Crea tablas (sin borrar datos existentes)"""
    db.create_all()
    print("Base de datos lista.")

def insertar_datos():
    """Inserta datos de prueba"""

    # Evitar duplicados si ya existen datos
    if Autor.query.first():
        print("Los datos ya existen.")
        return

    autor1 = Autor(nombre="Gabriel García Márquez", nacionalidad="Colombiana")
    autor2 = Autor(nombre="J.K. Rowling", nacionalidad="Británica")
    autor3 = Autor(nombre="Isaac Asimov", nacionalidad="Estadounidense")

    gen1 = Genero(nombre="Ficción")
    gen2 = Genero(nombre="Ciencia")
    gen3 = Genero(nombre="Matemáticas")
    gen4 = Genero(nombre="Historia")

    libro1 = Libro(titulo="Cien años de soledad", anio=1967, autor=autor1)
    libro1.generos.extend([gen1, gen4])

    libro2 = Libro(titulo="El amor en los tiempos del cólera", anio=1985, autor=autor1)
    libro2.generos.append(gen1)

    libro3 = Libro(titulo="Harry Potter y la piedra filosofal", anio=1997, autor=autor2)
    libro3.generos.append(gen1)

    libro4 = Libro(titulo="Fundación", anio=1951, autor=autor3)
    libro4.generos.extend([gen1, gen2, gen3])  # ahora usa Matemáticas

    libro5 = Libro(titulo="Yo, Robot", anio=1950, autor=autor3)
    libro5.generos.append(gen2)

    db.session.add_all([
        autor1, autor2, autor3,
        gen1, gen2, gen3, gen4,
        libro1, libro2, libro3, libro4, libro5
    ])
    db.session.commit()

    print("Datos insertados.")

def consultar_datos():
    print("\n=== AUTORES Y SUS LIBROS ===")
    for autor in Autor.query.all():
        print(f"\n{autor.nombre} ({autor.nacionalidad})")
        for libro in autor.libros:
            print(f"  - {libro.titulo} ({libro.anio})")

    print("\n=== GÉNEROS Y SUS LIBROS ===")
    for genero in Genero.query.all():
        print(f"\n{genero.nombre}")
        for libro in genero.libros:
            print(f"  - {libro.titulo} ({libro.anio})")

def actualizar_datos():
    libro = Libro.query.filter_by(titulo="Yo, Robot").first()
    if libro:
        libro.titulo = "Yo, Robot (Edición Revisada)"
        db.session.commit()
        print("Libro actualizado correctamente.")
    else:
        print("Libro no encontrado.")

def eliminar_datos():
    autor = Autor.query.filter_by(nombre="J.K. Rowling").first()
    if autor:
        print(f"Eliminando autor: {autor.nombre}")
        db.session.delete(autor)
        db.session.commit()
        print("Autor eliminado con sus libros.")
    else:
        print("Autor no encontrado.")


# ---------- EJECUCIÓN ----------

if __name__ == "__main__":
    with app.app_context():
        #init_db()
        #insertar_datos()
        #consultar_datos()
        actualizar_datos()
        #eliminar_datos()

      
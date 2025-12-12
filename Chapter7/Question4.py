from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

class Book(Base):
    __tablename__ = "books"
    id = Column(Integer, primary_key=True)
    title = Column(String)
    author = Column(String)

engine = create_engine("sqlite:///books.db")
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

b1 = Book(title="Python Basics", author="Guido")
b2 = Book(title="AI with Python", author="Mohamed")
session.add(b1)
session.add(b2)
session.commit()
books = session.query(Book).all()
for book in books:
    print(book)


from sqlalchemy import inspect
from app import create_app
from database import db, User, Post

app = create_app()

with app.app_context():
    inspector = inspect(db.engine)
    indexes = inspector.get_indexes("posts")
    for index in indexes:
        print(f"Index name: {index['name']}, Columns: {index['column_names']}, Unique: {index['unique']}")
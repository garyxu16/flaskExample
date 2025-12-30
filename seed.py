from app import create_app
from database import db, User, Post

def seed_database():
    app = create_app()
    
    with app.app_context():
        # Optional: Clear existing data before seeding
        db.drop_all()
        db.create_all()

        print("Seeding database...")

        # 1. Create a user
        admin = User(username="admin_user", email="admin@example.com")
        db.session.add(admin)
        
        # 2. Add posts for that user
        post1 = Post(title="First Blog Post", author=admin)
        post2 = Post(title="Advanced Flask Tips", author=admin)
        
        db.session.add_all([post1, post2])
        
        # 3. Commit the changes
        db.session.commit()
        print("Database seeded successfully!")

if __name__ == "__main__":
    seed_database()

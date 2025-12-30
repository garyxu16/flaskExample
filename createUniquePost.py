from app import create_app
from database import db, User, Post

def create_unique_post():
    app = create_app()

    with app.app_context():
        db.session.execute(db.text("CREATE UNIQUE INDEX IF NOT EXISTS _title_user_uc ON posts (title, user_id)"))
        db.session.commit()

if __name__ == "__main__":
    create_unique_post()

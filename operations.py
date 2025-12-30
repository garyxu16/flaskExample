from database import db, User, Post
from sqlalchemy.dialects.sqlite import insert

def add_user_programmatically(app, username, email):
    with app.app_context():
        # Create an insert statement
        stmt = insert(User).values(username=username, email=email)
        
        # 'on_conflict_do_nothing' requires the column(s) with unique constraints
        stmt = stmt.on_conflict_do_nothing(index_elements=['email'])
        
        result = db.session.execute(stmt)
        db.session.commit()
        
        if result.rowcount == 0:
            print(f"User with email '{email}' already exists. Skipping.")
            return db.session.query(User).filter_by(email=email).first()
        
        print(f"User '{username}' added successfully.")
        return db.session.query(User).filter_by(email=email).first()

def add_post_programmatically(app, title, user_id):
    with app.app_context():
        #  print input
        print("title: ", title, ", user_id=", user_id)
        stmt = insert(Post).values(title=title, user_id=user_id)
        
        print("stmt=", stmt)
        # Assumes a UniqueConstraint on (title, user_id) exists in your Model
        stmt = stmt.on_conflict_do_nothing(index_elements=['title', 'user_id'])
        
        result = db.session.execute(stmt)
        db.session.commit()
        
        if result.rowcount == 0:
            print(f"Post '{title}' already exists for this user.")
        else:
            print(f"Post '{title}' added for user ID {user_id}.")
        
        return db.session.query(Post).filter_by(title=title, user_id=user_id).first()

        # new_post = Post(title=title, user_id=user_id)
        # db.session.add(new_post)
        # db.session.commit()
        # print(f"Post '{title}' added for user ID {user_id}.")
        # return new_post








from app import create_app
from operations import add_user_programmatically, add_post_programmatically

# Initialize the app instance
app = create_app()

# Programmatically add data
user = add_user_programmatically(app, "tech_guru", "guru@example.com")
print("user id is ", user.id)
add_post_programmatically(app, "Advanced Flask 2025", user.id)

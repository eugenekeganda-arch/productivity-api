from app import create_app
from app.extensions import db
from app.models import User, Note

app = create_app()

with app.app_context():
    db.drop_all()
    db.create_all()

    user = User(username="testuser")
    user.set_password("password")

    db.session.add(user)
    db.session.commit()

    note1 = Note(title="First Note", content="Hello", user_id=user.id)
    note2 = Note(title="Second Note", content="World", user_id=user.id)

    db.session.add_all([note1, note2])
    db.session.commit()

    print("Seeded!")
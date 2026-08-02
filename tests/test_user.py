from models.user import User

user = User(
    user_id="user_001",
    name ="Balaji",
    email ="balajiyadhev2011@gmail.com"
)
print(user)
print(user.user_id)
print(user.name)
print(user.email)
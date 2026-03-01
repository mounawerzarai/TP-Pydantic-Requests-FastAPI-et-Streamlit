"""""
from pydantic import BaseModel


class User(BaseModel):
    name: str
    email: str
    account_id: int


user = User(
    name="Salah",
    email="salah@gmail.com",
    account_id=12345,
)

print(user)
"""




from pydantic import BaseModel

class User(BaseModel):
    name: str
    email: str
    account_id: int

user = User(name = 'Ali', email = 'ali@gmailcom', account_id = '1234')
print(user)
# convert to json
user_json_str = user.model_dump_json()
print(user_json_str)








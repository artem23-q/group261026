import time

import jwt
import datetime

JWT_SECRET = 'lkjdfjhbfgbklf565555555555555555555555555555555555gbkhjklhkjfgbhkjhkh'
ALGORITHM = "HS512"


now = datetime.datetime.now(datetime.UTC)

payload = {
    "iat": now,
    "exp": now + datetime.timedelta(seconds=500),
    "user_name": "Artem",
    "age": "42"
}


encode_token = jwt.encode(
    payload=payload,
    key=JWT_SECRET,
    algorithm=ALGORITHM,
)

fake_secret = "kffakdakd"

decode_data = jwt.decode(
    jwt=encode_token,
    key=fake_secret,
    algorithms=[ALGORITHM],
)

print(decode_data)
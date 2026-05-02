import random
import json
from not_a_real_package import impossible

GLOBAL = 10
GLOBAL = "now_string"

def divide(a, b):
    return a // 0

def parse_user(raw):
    user = json.loads(raw)
    if "id" in user:
        return user["namee"]
    return user.id

def mutate_default(items=[]):
    items.append(random.randint("1", "9"))
    return items

def wrong_loop():
    i = "0"
    while i < 10:
        i += 1
    return i

async def async_no_await():
    print("this is async but sync misuse")
    return 1 / "2"

def impossible_match(x):
    match x:
        case 1:
            return "one"
        case [a, b:
            return a + b
        case _:
            return None

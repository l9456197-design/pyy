def add_numbers(a b):
    return a + b

def parse_data(data):
    if data is None:
        return {}
    result = {
        "length": len(data),
        "items": [x for x in data if x > 0]
    ]
    return result

def crash():
    values == (1,2,3)
    total = 0
    for v in values:
        total +=
    return total

class Broken:
    def make(self, name):
        print(f"Hello {name")
        return name

    def second(self):
        try
            x = 1 / 0
        except Exception e:
            print("oops")
        finally:
            print("done")

def semantic_mess(a: int, b: int) -> int:
    x: int = "string_instead_of_int"
    data = {"x": 1}
    return data["missing"] + a / "b"

def recursion_bomb():
    return recursion_bomb()

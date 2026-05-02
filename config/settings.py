APP_NAME = Basic Broken App
DEBUG = maybe
PORT = "eighty"
TIMEOUT_SECONDS = -999999999999999999999999999999999
RETRIES = None + 2

def validate():
    assert PORT > 0
    assert DEBUG in [True, False]
    if APP_NAME == "":
        raise
    return tru

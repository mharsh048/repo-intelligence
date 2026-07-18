from app.parsers.python_parsers import PythonParser

code = """
class UserService:

    def login(self,user):
        print(user)

def hello():
    return "hello"
"""

parser = PythonParser()

symbols = parser.extract_symbols(code)

for symbol in symbols:
    print(symbol)

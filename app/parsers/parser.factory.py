from app.parsers.python_parser import PythonParser


class ParserFactory:

    @staticmethod
    def get_parser(language: str):

        if language == "python":
            return PythonParser()

        return None

from tree_sitter import Language, Parser
import tree_sitter_python

PY_LANGUAGE = Language(tree_sitter_python.language())


class PythonParser:

    def __init__(self):
        self.parser = Parser(PY_LANGUAGE)

    def parse(self, code: str):
        return self.parser.parse(
            bytes(code, "utf8")
        )

    def extract_symbols(self, code: str):

        tree = self.parse(code)

        symbols = []

        self._visit(
            tree.root_node,
            code,
            symbols
        )

        return symbols

    def _visit(
        self,
        node,
        source,
        symbols
    ):

        if node.type in [
            "function_definition",
            "class_definition"
        ]:

            name_node = node.child_by_field_name("name")

            if name_node:

                symbols.append(
                    {
                        "name": source[
                            name_node.start_byte:
                            name_node.end_byte
                        ],

                        "type": node.type,

                        "start_line": node.start_point[0] + 1,

                        "end_line": node.end_point[0] + 1,

                        "content": source[
                            node.start_byte:
                            node.end_byte
                        ]
                    }
                )

        for child in node.children:
            self._visit(
                child,
                source,
                symbols
            )

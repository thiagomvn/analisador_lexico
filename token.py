class Token:
    def __init__(self, token_type, text, line=1, column=1):
        self.type = token_type
        self.text = text
        self.line = line
        self.column = column

    def get_type(self):
        return self.type

    def get_text(self):
        return self.text

    def get_line(self):
        return self.line

    def get_column(self):
        return self.column

    def __str__(self):
        # Handles both Enum and string/int types for token_type
        type_str = getattr(self.type, 'value', str(self.type))
        return (f"Token [type={type_str}, text={self.text}, "
                f"line={self.line}, column={self.column}]")

    def __repr__(self):
        return (f"Token(type={repr(self.type)}, text={repr(self.text)}, "
                f"line={self.line}, column={self.column})")
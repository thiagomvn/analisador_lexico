from token_type import TokenType
from token import Token

class Scanner:
    def __init__(self, filename):
        self.reserved_words = {
            'int': TokenType.INT,
            'float': TokenType.FLOAT,
            'print': TokenType.PRINT,
            'if': TokenType.IF,
            'else': TokenType.ELSE
        }
        
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                self.source_code = f.read()
        except FileNotFoundError:
            print(f"Error: File {filename} not found")
            self.source_code = ""
        
        self.pos = 0
        self.line = 1
        self.column = 1
        self.state = 0
    
    def is_eof(self):
        return self.pos >= len(self.source_code)
    
    def is_letter(self, c):
        return ('a' <= c <= 'z') or ('A' <= c <= 'Z') or c == '_'
    
    def is_digit(self, c):
        return '0' <= c <= '9'
    
    def is_whitespace(self, c):
        return c in ' \t\n\r'
    
    def next_char(self):
        if self.is_eof():
            return '\0'
        
        c = self.source_code[self.pos]
        self.pos += 1
        
        if c == '\n':
            self.line += 1
            self.column = 1
        else:
            self.column += 1
            
        return c
    
    def peek_char(self, offset=0):
        peek_pos = self.pos + offset
        if peek_pos >= len(self.source_code):
            return '\0'
        return self.source_code[peek_pos]
    
    def back(self):
        if self.pos > 0:
            self.pos -= 1
            if self.pos > 0 and self.source_code[self.pos] == '\n':
                self.line -= 1
                # Recalculate column
                col = 1
                for i in range(self.pos - 1, -1, -1):
                    if self.source_code[i] == '\n':
                        break
                    col += 1
                self.column = col
            else:
                self.column -= 1
    
    def skip_whitespace(self):
        while not self.is_eof() and self.is_whitespace(self.peek_char()):
            self.next_char()
    
    def skip_single_line_comment(self):
        self.next_char()  # Skip #
        while not self.is_eof() and self.peek_char() not in '\n\r':
            self.next_char()
    
    def skip_multi_line_comment(self):
        self.next_char()  # Skip /
        self.next_char()  # Skip *
        
        while not self.is_eof():
            if self.peek_char() == '*' and self.peek_char(1) == '/':
                self.next_char()  # Skip *
                self.next_char()  # Skip /
                break
            self.next_char()
    
    def read_identifier(self, start_line, start_column):
        content = ""
        while not self.is_eof() and (self.is_letter(self.peek_char()) or self.is_digit(self.peek_char())):
            content += self.next_char()
        
        # Check if it's a reserved word
        token_type = self.reserved_words.get(content, TokenType.IDENTIFIER)
        return Token(token_type, content, start_line, start_column)
    
    def read_number(self, start_line, start_column):
        content = ""
        has_dot = False
        
        # Handle numbers starting with dot (.456)
        if self.peek_char() == '.':
            has_dot = True
            content += self.next_char()
            
            # Must have digits after the dot
            if not self.is_digit(self.peek_char()):
                return Token(TokenType.ERROR, 
                           f"Invalid number format at line {start_line}, column {start_column}")
        
        # Read digits before dot
        while not self.is_eof() and self.is_digit(self.peek_char()):
            content += self.next_char()
        
        # Handle decimal point
        if not has_dot and self.peek_char() == '.':
            # Check if there are digits after the dot
            if self.is_digit(self.peek_char(1)):
                has_dot = True
                content += self.next_char()  # Add the dot
                
                # Read digits after dot
                while not self.is_eof() and self.is_digit(self.peek_char()):
                    content += self.next_char()
            # If no digits after dot, it's invalid (1., 12., etc.)
            elif not self.is_letter(self.peek_char(1)) and self.peek_char(1) not in '()+-*/=<>!':
                return Token(TokenType.ERROR, 
                           f"Invalid number format at line {start_line}, column {start_column}")
        
        return Token(TokenType.NUMBER, content, start_line, start_column)
    
    def create_error_token(self, message, char):
        return Token(TokenType.ERROR, f"{message}: '{char}' at line {self.line}, column {self.column}")
    
    def next_token(self):
        while True:
            self.skip_whitespace()
            
            if self.is_eof():
                return None
            
            current_char = self.peek_char()
            start_line = self.line
            start_column = self.column
            
            # Handle comments
            if current_char == '#':
                self.skip_single_line_comment()
                continue
            elif current_char == '/' and self.peek_char(1) == '*':
                self.skip_multi_line_comment()
                continue
            
            # Handle identifiers and reserved words
            if self.is_letter(current_char):
                return self.read_identifier(start_line, start_column)
            
            # Handle numbers
            if self.is_digit(current_char) or current_char == '.':
                return self.read_number(start_line, start_column)
            
            # Handle operators and symbols
            current_char = self.next_char()
            
            if current_char == '+':
                return Token(TokenType.PLUS, '+', start_line, start_column)
            elif current_char == '-':
                return Token(TokenType.MINUS, '-', start_line, start_column)
            elif current_char == '*':
                return Token(TokenType.MULTIPLY, '*', start_line, start_column)
            elif current_char == '/':
                return Token(TokenType.DIVIDE, '/', start_line, start_column)
            elif current_char == '(':
                return Token(TokenType.LPAREN, '(', start_line, start_column)
            elif current_char == ')':
                return Token(TokenType.RPAREN, ')', start_line, start_column)
            elif current_char == '=':
                if self.peek_char() == '=':
                    self.next_char()
                    return Token(TokenType.EQUAL, '==', start_line, start_column)
                return Token(TokenType.ASSIGNMENT, '=', start_line, start_column)
            elif current_char == '>':
                if self.peek_char() == '=':
                    self.next_char()
                    return Token(TokenType.GREATER_EQUAL, '>=', start_line, start_column)
                return Token(TokenType.GREATER, '>', start_line, start_column)
            elif current_char == '<':
                if self.peek_char() == '=':
                    self.next_char()
                    return Token(TokenType.LESS_EQUAL, '<=', start_line, start_column)
                return Token(TokenType.LESS, '<', start_line, start_column)
            elif current_char == '!':
                if self.peek_char() == '=':
                    self.next_char()
                    return Token(TokenType.NOT_EQUAL, '!=', start_line, start_column)
                return self.create_error_token("Unexpected character", current_char)
            else:
                # Invalid character - lexical error
                return self.create_error_token("Invalid character", current_char)

from enum import Enum

class TokenType(Enum):
    # Identifiers and literals
    IDENTIFIER = "IDENTIFIER"
    NUMBER = "NUMBER"
    
    # Mathematical operators
    PLUS = "PLUS"
    MINUS = "MINUS"
    MULTIPLY = "MULTIPLY"
    DIVIDE = "DIVIDE"
    
    # Assignment operator
    ASSIGNMENT = "ASSIGNMENT"
    
    # Relational operators
    GREATER = "GREATER"
    GREATER_EQUAL = "GREATER_EQUAL"
    LESS = "LESS"
    LESS_EQUAL = "LESS_EQUAL"
    NOT_EQUAL = "NOT_EQUAL"
    EQUAL = "EQUAL"
    
    # Parentheses
    LPAREN = "LPAREN"
    RPAREN = "RPAREN"
    
    # Reserved words
    INT = "INT"
    FLOAT = "FLOAT"
    PRINT = "PRINT"
    IF = "IF"
    ELSE = "ELSE"
    
    # Error token
    ERROR = "ERROR"

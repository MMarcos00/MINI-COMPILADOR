from dataclasses import dataclass
from typing import List, Any, Optional
from enum import Enum

# Operadores
class BinaryOperator(Enum):
    PLUS = '+'
    MINUS = '-'
    TIMES = '*'
    DIVIDE = '/'
    MOD = '%'
    EQ = '=='
    NE = '!='
    GT = '>'
    LT = '<'
    GE = '>='
    LE = '<='
    AND = 'and'
    OR = 'or'

class UnaryOperator(Enum):
    NOT = 'not'

# Clases base
class ASTNode:
    pass

class Statement(ASTNode):
    pass

class Expression(ASTNode):
    pass

# Programa completo
@dataclass
class Program(ASTNode):
    statements: List[Statement]

# Declaraciones
@dataclass
class VariableDeclaration(Statement):
    name: str
    value: Expression

# Instrucciones
@dataclass
class EchoStatement(Statement):
    expression: Expression

@dataclass
class IfStatement(Statement):
    condition: Expression
    then_block: 'Block'
    else_block: Optional['Block']

@dataclass
class WhileStatement(Statement):
    condition: Expression
    body: 'Block'

@dataclass
class ForStatement(Statement):
    variable: str
    start: int
    end: int
    body: 'Block'

@dataclass
class FunctionDeclaration(Statement):
    name: str
    parameters: List[str]
    body: 'Block'

@dataclass
class ReturnStatement(Statement):
    value: Expression

@dataclass
class BreakStatement(Statement):
    pass

@dataclass
class ContinueStatement(Statement):
    pass

@dataclass
class ReadStatement(Statement):
    variable: str

@dataclass
class ExpressionStatement(Statement):
    expression: Expression

# Bloques
@dataclass
class Block(Statement):
    statements: List[Statement]

# Expresiones
@dataclass
class BinaryOperation(Expression):
    left: Expression
    operator: BinaryOperator
    right: Expression

@dataclass
class UnaryOperation(Expression):
    operator: UnaryOperator
    operand: Expression

@dataclass
class NumberLiteral(Expression):
    value: int

@dataclass
class StringLiteral(Expression):
    value: str

@dataclass
class VariableReference(Expression):
    name: str

@dataclass
class FunctionCall(Expression):
    name: str
    arguments: List[Expression]
import ply.yacc as yacc
from src.lexer import tokens, errores_lexicos, limpiar_errores, lexer
from src.ast import *
from src.symbol_table import SymbolTable

# Lista de errores sintácticos
errores_sintacticos = []
# Tabla de símbolos global
tabla_simbolos = SymbolTable()

# Precedencia de operadores
precedence = (
    ('left', 'OR'),
    ('left', 'AND'),
    ('left', 'NOT'),
    ('left', 'EQ', 'NE'),
    ('left', 'GT', 'LT', 'GE', 'LE'),
    ('left', 'PLUS', 'MINUS'),
    ('left', 'TIMES', 'DIVIDE', 'MOD'),
)

def p_program(p):
    '''program : statements'''
    p[0] = Program(p[1])

def p_statements(p):
    '''statements : statement
                  | statements statement'''
    if len(p) == 2:
        p[0] = [p[1]]
    else:
        p[0] = p[1] + [p[2]]

def p_statement(p):
    '''statement : declaration SEMICOLON
                 | declaration
                 | echo_statement SEMICOLON
                 | echo_statement
                 | if_statement
                 | while_statement
                 | for_statement
                 | function_declaration
                 | return_statement SEMICOLON
                 | return_statement
                 | break_statement SEMICOLON
                 | break_statement
                 | continue_statement SEMICOLON
                 | continue_statement
                 | read_statement SEMICOLON
                 | read_statement
                 | expression SEMICOLON
                 | expression'''
    p[0] = p[1]

def p_declaration(p):
    '''declaration : VAR IDENTIFIER ASSIGN expression'''
    p[0] = VariableDeclaration(p[2], p[4])
    tabla_simbolos.add_symbol(p[2], 'variable', None, p.lineno(2), p.lexpos(2))

def p_assignment(p):
    '''assignment : IDENTIFIER ASSIGN expression'''
    p[0] = VariableDeclaration(p[1], p[3])

def p_statement_assignment(p):
    '''statement : assignment SEMICOLON
                 | assignment'''
    p[0] = p[1]
def p_echo_statement(p):
    '''echo_statement : ECHO expression'''
    p[0] = EchoStatement(p[2])

def p_if_statement(p):
    '''if_statement : IF expression THEN block FI
                    | IF expression THEN block ELSE block FI'''
    if len(p) == 6:
        p[0] = IfStatement(p[2], p[4], None)
    else:
        p[0] = IfStatement(p[2], p[4], p[6])

def p_while_statement(p):
    '''while_statement : WHILE expression DO block DONE'''
    p[0] = WhileStatement(p[2], p[4])

def p_for_statement(p):
    '''for_statement : FOR IDENTIFIER IN NUMBER DOTDOT NUMBER DO block DONE'''
    p[0] = ForStatement(p[2], p[4], p[6], p[8])

def p_function_declaration(p):
    '''function_declaration : FUNCTION IDENTIFIER LPAREN RPAREN block
                            | FUNCTION IDENTIFIER LPAREN parameters RPAREN block'''
    if len(p) == 6:
        p[0] = FunctionDeclaration(p[2], [], p[5])
    else:
        p[0] = FunctionDeclaration(p[2], p[4], p[6])
    tabla_simbolos.add_symbol(p[2], 'function', None, p.lineno(2), p.lexpos(2))

def p_parameters(p):
    '''parameters : IDENTIFIER
                  | parameters COMMA IDENTIFIER'''
    if len(p) == 2:
        p[0] = [p[1]]
    else:
        p[0] = p[1] + [p[3]]

def p_return_statement(p):
    '''return_statement : RETURN expression'''
    p[0] = ReturnStatement(p[2])

def p_break_statement(p):
    '''break_statement : BREAK'''
    p[0] = BreakStatement()

def p_continue_statement(p):
    '''continue_statement : CONTINUE'''
    p[0] = ContinueStatement()

def p_read_statement(p):
    '''read_statement : READ IDENTIFIER'''
    p[0] = ReadStatement(p[2])

def p_block(p):
    '''block : LBRACE statements RBRACE
             | statement'''
    if len(p) == 4:
        p[0] = Block(p[2])
    else:
        p[0] = Block([p[1]])

def p_expression_binary(p):
    '''expression : expression PLUS expression
                  | expression MINUS expression
                  | expression TIMES expression
                  | expression DIVIDE expression
                  | expression MOD expression
                  | expression EQ expression
                  | expression NE expression
                  | expression GT expression
                  | expression LT expression
                  | expression GE expression
                  | expression LE expression
                  | expression AND expression
                  | expression OR expression'''
    operator_map = {
        '+': BinaryOperator.PLUS,
        '-': BinaryOperator.MINUS,
        '*': BinaryOperator.TIMES,
        '/': BinaryOperator.DIVIDE,
        '%': BinaryOperator.MOD,
        '==': BinaryOperator.EQ,
        '!=': BinaryOperator.NE,
        '>': BinaryOperator.GT,
        '<': BinaryOperator.LT,
        '>=': BinaryOperator.GE,
        '<=': BinaryOperator.LE,
        'and': BinaryOperator.AND,
        'or': BinaryOperator.OR,
    }
    p[0] = BinaryOperation(p[1], operator_map[p[2]], p[3])

def p_expression_unary(p):
    '''expression : NOT expression'''
    p[0] = UnaryOperation(UnaryOperator.NOT, p[2])

def p_expression_group(p):
    '''expression : LPAREN expression RPAREN'''
    p[0] = p[2]

def p_expression_number(p):
    '''expression : NUMBER'''
    p[0] = NumberLiteral(p[1])

def p_expression_string(p):
    '''expression : STRING'''
    p[0] = StringLiteral(p[1])

def p_expression_identifier(p):
    '''expression : IDENTIFIER'''
    p[0] = VariableReference(p[1])

def p_expression_function_call(p):
    '''expression : IDENTIFIER LPAREN RPAREN
                  | IDENTIFIER LPAREN arguments RPAREN'''
    if len(p) == 4:
        p[0] = FunctionCall(p[1], [])
    else:
        p[0] = FunctionCall(p[1], p[3])

def p_arguments(p):
    '''arguments : expression
                 | arguments COMMA expression'''
    if len(p) == 2:
        p[0] = [p[1]]
    else:
        p[0] = p[1] + [p[3]]

# REGLAS PARA DETECTAR ERRORES SINTÁCTICOS COMUNES

# Error: Variable sin valor (var x =)
def p_declaration_missing_value(p):
    '''declaration : VAR IDENTIFIER ASSIGN error'''
    errores_sintacticos.append({
        'mensaje': "Error sintáctico: falta expresión después de '='",
        'linea': p.lineno(2),
        'columna': p.lexpos(2)
    })
    p[0] = VariableDeclaration(p[2], NumberLiteral(0))



# Error: Paréntesis sin cerrar
def p_expression_paren_error(p):
    '''expression : LPAREN expression'''
    errores_sintacticos.append({
        'mensaje': "Error sintáctico: falta cerrar paréntesis ')'",
        'linea': p.lineno(1),
        'columna': p.lexpos(1)
    })
    p[0] = p[2]

# Error: If sin condición
def p_if_missing_condition(p):
    '''if_statement : IF error THEN block FI
                    | IF error THEN block ELSE block FI'''
    errores_sintacticos.append({
        'mensaje': "Error sintáctico: falta condición después de 'if'",
        'linea': p.lineno(1),
        'columna': p.lexpos(1)
    })
    p[0] = IfStatement(NumberLiteral(1), p[4], p[6] if len(p) > 6 else None)

def p_error(p):
    global errores_sintacticos
    if p:
        errores_sintacticos.append({
            'mensaje': f"Error sintáctico: token '{p.value}' no esperado",
            'linea': p.lineno,
            'columna': p.lexpos
        })
        # Saltar el token problemático
        parser.errok()
    else:
        errores_sintacticos.append({
            'mensaje': "Error sintáctico: fin de archivo inesperado",
            'linea': 'EOF',
            'columna': 'EOF'
        })

# Construir el parser - con optimización desactivada para depuración
parser = yacc.yacc(debug=False, write_tables=False)

def limpiar_errores_sintacticos():
    global errores_sintacticos
    errores_sintacticos.clear()

def limpiar_tabla_simbolos():
    global tabla_simbolos
    tabla_simbolos = SymbolTable()
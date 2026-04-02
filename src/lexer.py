import ply.lex as lex

# Lista de errores léxicos
errores_lexicos = []

# Palabras reservadas del lenguaje (inspiradas en bash)
reserved = {
    'var': 'VAR',
    'echo': 'ECHO',
    'if': 'IF',
    'else': 'ELSE',
    'fi': 'FI',
    'while': 'WHILE',
    'do': 'DO',
    'done': 'DONE',
    'for': 'FOR',
    'in': 'IN',
    'function': 'FUNCTION',
    'return': 'RETURN',
    'break': 'BREAK',
    'continue': 'CONTINUE',
    'read': 'READ',
    'and': 'AND',
    'or': 'OR',
    'not': 'NOT',
    'then': 'THEN'
}

# Lista de todos los tokens
tokens = [
    'IDENTIFIER',
    'NUMBER',
    'STRING',
    'ASSIGN',
    'PLUS',
    'MINUS',
    'TIMES',
    'DIVIDE',
    'MOD',
    'EQ',
    'NE',
    'GT',
    'LT',
    'GE',
    'LE',
    'LPAREN',
    'RPAREN',
    'LBRACE',
    'RBRACE',
    'SEMICOLON',
    'COMMA',
    'DOTDOT'
] + list(reserved.values())

# Definición de operadores y símbolos (expresiones regulares)
t_ASSIGN = r'='
t_PLUS = r'\+'
t_MINUS = r'-'
t_TIMES = r'\*'
t_DIVIDE = r'/'
t_MOD = r'%'
t_EQ = r'=='
t_NE = r'!='
t_GT = r'>'
t_LT = r'<'
t_GE = r'>='
t_LE = r'<='
t_LPAREN = r'\('
t_RPAREN = r'\)'
t_LBRACE = r'\{'
t_RBRACE = r'\}'
t_SEMICOLON = r';'
t_COMMA = r','
t_DOTDOT = r'\.\.'

# Definición de identificadores y números
def t_IDENTIFIER(t):
    r'[a-zA-Z_][a-zA-Z0-9_]*'
    # Verificar si es palabra reservada
    t.type = reserved.get(t.value, 'IDENTIFIER')
    return t

def t_NUMBER(t):
    r'\d+'
    t.value = int(t.value)
    return t

def t_STRING(t):
    r'\"([^\\\n]|\\.)*\"|\'([^\\\n]|\\.)*\''
    # Quitar las comillas
    t.value = t.value[1:-1]
    return t

# Comentarios (estilo bash: # hasta fin de línea)
def t_COMMENT(t):
    r'\#.*'
    pass  # Ignorar comentarios

# Ignorar espacios y tabs
t_ignore = ' \t'

# Manejo de nuevas líneas
def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

# Manejo de errores léxicos
def t_error(t):
    errores_lexicos.append({
        'mensaje': f'Caracter no permitido: {t.value[0]}',
        'linea': t.lineno,
        'columna': find_column(t.lexer.lexdata, t)
    })
    t.lexer.skip(1)

# Función para obtener la columna
def find_column(input, token):
    last_cr = input.rfind('\n', 0, token.lexpos)
    if last_cr < 0:
        last_cr = 0
    column = (token.lexpos - last_cr) + 1
    return column

# Construir el lexer
lexer = lex.lex()

def limpiar_errores():
    global errores_lexicos
    errores_lexicos.clear()
    lexer.lineno = 1
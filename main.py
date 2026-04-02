import sys
import os
import src.lexer as lexer_module
import src.parser as parser_module
from src.lexer import lexer
from src.parser import parser
from src.ast import *
from src.interpreter import Interpreter
# Obtener la ruta de la carpeta donde está el ejecutable
def obtener_ruta_base():
    if getattr(sys, 'frozen', False):
        # Estamos ejecutando desde un .exe
        return os.path.dirname(sys.executable)
    else:
        # Estamos ejecutando desde Python
        return os.path.dirname(os.path.abspath(__file__))

RUTA_BASE = obtener_ruta_base()

def limpiar_pantalla():
    """Limpia la pantalla de la consola"""
    os.system('cls' if os.name == 'nt' else 'clear')


def mostrar_encabezado():
    """Muestra el encabezado del compilador"""
    print("""
    ╔══════════════════════════════════════════════════════════════════════════════╗
    ║                         COMPILADOR BASHLANG v1.0                             ║
    ║                   Lenguaje inspirado en Bash de Linux                        ║
    ║                           Curso: Compiladores                                ║
    ║                        Marcos Emanuel Méndez Ortega                          ║
    ║                                   2026                                       ║
    ╚══════════════════════════════════════════════════════════════════════════════╝
    """)


def mostrar_menu_principal():
    """Muestra el menú principal"""
    print("\n" + "═" * 70)
    print("                         📋 MENÚ PRINCIPAL")
    print("═" * 70)
    print("""
    ┌─────────────────────────────────────────────────────────────────────┐
    │                                                                     │
    │   1. ✏️  Escribir y ejecutar código (Modo interactivo)              │
    │   2. 📁  Analizar archivo .bashlang                                 │
    │   3. 🧪  Ejecutar pruebas (5 válidos + 5 inválidos)                 │
    │   4. 📖  Ver ejemplos de sintaxis del lenguaje                      │
    │   5. 📊  Ver tabla de símbolos y errores de última ejecución        │
    │   6. 📚  Ver documentación del lenguaje (BNF, palabras reservadas)  │
    │   7. ❌  Salir                                                      │
    │                                                                     │
    └─────────────────────────────────────────────────────────────────────┘
    """)


def mostrar_ejemplos_sintaxis():
    """Muestra ejemplos de sintaxis del lenguaje"""
    limpiar_pantalla()
    mostrar_encabezado()

    print("\n" + "═" * 70)
    print("                    📖 EJEMPLOS DE SINTAXIS - BASHLANG")
    print("═" * 70)

    print("""
    ╔══════════════════════════════════════════════════════════════════════════════╗
    ║ 1. VARIABLES                                                                 ║
    ╠══════════════════════════════════════════════════════════════════════════════╣
    ║                                                                              ║
    ║    var nombre = "Juan"        # Variable string                              ║
    ║    var edad = 25              # Variable numérica                            ║
    ║    var resultado = 5 + 3      # Variable con expresión                       ║
    ║                                                                              ║
    ╚══════════════════════════════════════════════════════════════════════════════╝

    ╔══════════════════════════════════════════════════════════════════════════════╗
    ║ 2. IMPRIMIR (echo)                                                           ║
    ╠══════════════════════════════════════════════════════════════════════════════╣
    ║                                                                              ║
    ║    echo "Hola mundo"           # Imprime un string                           ║
    ║    echo nombre                 # Imprime una variable                        ║
    ║    echo "Edad: " + edad        # Concatenación                               ║
    ║                                                                              ║
    ╚══════════════════════════════════════════════════════════════════════════════╝

    ╔══════════════════════════════════════════════════════════════════════════════╗
    ║ 3. OPERADORES                                                                ║
    ╠══════════════════════════════════════════════════════════════════════════════╣
    ║                                                                              ║
    ║    Aritméticos:  +   -   *   /   %                                           ║
    ║    Comparación:  ==  !=  >   <   >=  <=                                      ║
    ║    Lógicos:      and or not                                                  ║
    ║    Asignación:   =                                                           ║
    ║                                                                              ║
    ║    Ejemplos:                                                                 ║
    ║        var suma = 10 + 5                                                     ║
    ║        if edad >= 18 then ...                                                ║
    ║        if x > 5 and y < 10 then ...                                          ║
    ║                                                                              ║
    ╚══════════════════════════════════════════════════════════════════════════════╝

    ╔══════════════════════════════════════════════════════════════════════════════╗
    ║ 4. CONDICIONALES (if/else/fi)                                                ║
    ╠══════════════════════════════════════════════════════════════════════════════╣
    ║                                                                              ║
    ║    if edad >= 18 then                                                        ║
    ║        echo "Mayor de edad"                                                  ║
    ║    else                                                                      ║
    ║        echo "Menor de edad"                                                  ║
    ║    fi                                                                        ║
    ║                                                                              ║
    ╚══════════════════════════════════════════════════════════════════════════════╝

    ╔══════════════════════════════════════════════════════════════════════════════╗
    ║ 5. CICLO WHILE                                                                ║
    ╠══════════════════════════════════════════════════════════════════════════════╣
    ║                                                                              ║
    ║    var contador = 1                                                          ║
    ║    while contador <= 5 do                                                    ║
    ║        echo "Número: " + contador                                            ║
    ║        contador = contador + 1                                               ║
    ║    done                                                                      ║
    ║                                                                              ║
    ╚══════════════════════════════════════════════════════════════════════════════╝

    ╔══════════════════════════════════════════════════════════════════════════════╗
    ║ 6. CICLO FOR                                                                  ║
    ╠══════════════════════════════════════════════════════════════════════════════╣
    ║                                                                              ║
    ║    for i in 1..10 do                                                         ║
    ║        echo "Iteración: " + i                                                ║
    ║    done                                                                      ║
    ║                                                                              ║
    ╚══════════════════════════════════════════════════════════════════════════════╝

    ╔══════════════════════════════════════════════════════════════════════════════╗
    ║ 7. FUNCIONES                                                                  ║
    ╠══════════════════════════════════════════════════════════════════════════════╣
    ║                                                                              ║
    ║    function saludar(nombre) {                                                ║
    ║        echo "Hola, " + nombre                                                ║
    ║        return 0                                                              ║
    ║    }                                                                         ║
    ║    saludar("Mundo")                                                          ║
    ║                                                                              ║
    ║    function sumar(a, b) {                                                    ║
    ║        return a + b                                                          ║
    ║    }                                                                         ║
    ║    var resultado = sumar(5, 3)                                               ║
    ║                                                                              ║
    ╚══════════════════════════════════════════════════════════════════════════════╝

    ╔══════════════════════════════════════════════════════════════════════════════╗
    ║ 8. LEER ENTRADA (read)                                                        ║
    ╠══════════════════════════════════════════════════════════════════════════════╣
    ║                                                                              ║
    ║    read nombre                                                               ║
    ║    echo "Hola, " + nombre                                                    ║
    ║                                                                              ║
    ╚══════════════════════════════════════════════════════════════════════════════╝

    ╔══════════════════════════════════════════════════════════════════════════════╗
    ║ 9. COMENTARIOS                                                                ║
    ╠══════════════════════════════════════════════════════════════════════════════╣
    ║                                                                              ║
    ║    # Esto es un comentario de una línea                                      ║
    ║    var x = 10  # Comentario al final de línea                                ║
    ║                                                                              ║
    ╚══════════════════════════════════════════════════════════════════════════════╝
    """)

    input("\n📌 Presiona Enter para continuar...")


def mostrar_documentacion():
    """Muestra la documentación del lenguaje (BNF, palabras reservadas, etc.)"""
    limpiar_pantalla()
    mostrar_encabezado()

    print("\n" + "═" * 70)
    print("                    📚 DOCUMENTACIÓN DEL LENGUAJE")
    print("═" * 70)

    print("""
    ╔══════════════════════════════════════════════════════════════════════════════╗
    ║                          PALABRAS RESERVADAS (19)                            ║
    ╠══════════════════════════════════════════════════════════════════════════════╣
    ║                                                                              ║
    ║    var      - Declaración de variable    echo     - Imprimir en pantalla    ║
    ║    if       - Condicional                else     - Alternativa              ║
    ║    fi       - Cierre de if               then     - Entonces                 ║
    ║    while    - Ciclo mientras             do       - Inicio de ciclo          ║
    ║    done     - Cierre de ciclo            for      - Ciclo for                ║
    ║    in       - En (ciclo for)             function - Declarar función         ║
    ║    return   - Retornar valor             break    - Romper ciclo             ║
    ║    continue - Continuar ciclo            read     - Leer entrada             ║
    ║    and      - Operador lógico AND        or       - Operador lógico OR       ║
    ║    not      - Operador lógico NOT                                           ║
    ║                                                                              ║
    ╚══════════════════════════════════════════════════════════════════════════════╝

    ╔══════════════════════════════════════════════════════════════════════════════╗
    ║                          GRAMÁTICA (BNF)                                      ║
    ╠══════════════════════════════════════════════════════════════════════════════╣
    ║                                                                              ║
    ║    programa ::= instrucciones                                                ║
    ║    instrucciones ::= instruccion | instrucciones instruccion                 ║
    ║                                                                              ║
    ║    instruccion ::= declaracion ';'                                           ║
    ║                  | echo_statement ';'                                        ║
    ║                  | if_statement                                              ║
    ║                  | while_statement                                           ║
    ║                  | for_statement                                             ║
    ║                  | function_declaration                                      ║
    ║                  | return_statement ';'                                      ║
    ║                  | break_statement ';'                                       ║
    ║                  | continue_statement ';'                                    ║
    ║                  | read_statement ';'                                        ║
    ║                  | expresion ';'                                             ║
    ║                                                                              ║
    ║    declaracion ::= 'var' IDENTIFICADOR '=' expresion                         ║
    ║    echo_statement ::= 'echo' expresion                                       ║
    ║    if_statement ::= 'if' expresion 'then' bloque 'fi'                        ║
    ║                  | 'if' expresion 'then' bloque 'else' bloque 'fi'           ║
    ║    while_statement ::= 'while' expresion 'do' bloque 'done'                  ║
    ║    for_statement ::= 'for' IDENTIFICADOR 'in' NUMERO '..' NUMERO 'do' bloque 'done'║
    ║    function_declaration ::= 'function' IDENTIFICADOR '(' ')' bloque          ║
    ║                          | 'function' IDENTIFICADOR '(' parametros ')' bloque║
    ║                                                                              ║
    ║    bloque ::= '{' instrucciones '}' | instruccion                            ║
    ║    expresion ::= expresion '+' expresion                                     ║
    ║                | expresion '-' expresion                                     ║
    ║                | expresion '*' expresion                                     ║
    ║                | expresion '/' expresion                                     ║
    ║                | expresion '%' expresion                                     ║
    ║                | expresion '==' expresion                                    ║
    ║                | expresion '!=' expresion                                    ║
    ║                | expresion '>' expresion                                     ║
    ║                | expresion '<' expresion                                     ║
    ║                | expresion '>=' expresion                                    ║
    ║                | expresion '<=' expresion                                    ║
    ║                | expresion 'and' expresion                                   ║
    ║                | expresion 'or' expresion                                    ║
    ║                | 'not' expresion                                             ║
    ║                | '(' expresion ')'                                           ║
    ║                | NUMERO | STRING | IDENTIFICADOR                             ║
    ║                | IDENTIFICADOR '(' ')'                                       ║
    ║                | IDENTIFICADOR '(' argumentos ')'                            ║
    ║                                                                              ║
    ╚══════════════════════════════════════════════════════════════════════════════╝
    """)

    input("\n📌 Presiona Enter para continuar...")


def modo_interactivo():
    """Modo interactivo estilo Vim - Escribe código y ejecuta con :m"""
    limpiar_pantalla()
    mostrar_encabezado()

    print("""
    ╔══════════════════════════════════════════════════════════════════════════════╗
    ║                         MODO INTERACTIVO - BASHLANG                          ║
    ╠══════════════════════════════════════════════════════════════════════════════╣
    ║                                                                              ║
    ║  ✏️  Escribe tu código BashLang (puedes escribir varias líneas)             ║
    ║  🚀  Escribe ':m' para ejecutar el código escrito                           ║
    ║  🧹  Escribe ':c' para limpiar el buffer de código                          ║
    ║  📋  Escribe ':l' para mostrar el código actual                             ║
    ║  🔧  Escribe ':v' para mostrar variables declaradas                         ║
    ║  🧽  Escribe ':cl' para limpiar la pantalla                                 ║
    ║  ❓  Escribe ':help' para ver comandos y ejemplos                           ║
    ║  🚪  Escribe ':exit' para volver al menú                                     ║
    ║                                                                              ║
    ╚══════════════════════════════════════════════════════════════════════════════╝
    """)

    buffer = []
    interpreter = Interpreter()

    while True:
        try:
            linea = input(">>> ")

            if linea.startswith(':'):
                comando = linea[1:].strip().lower()

                if comando == 'm':
                    if not buffer:
                        print("\n   ⚠️ Buffer vacío. Escribe código antes de ejecutar.")
                        continue

                    codigo = "\n".join(buffer)
                    print("\n" + "─" * 50)
                    print("📊 RESULTADO DEL ANÁLISIS:")
                    print("─" * 50)

                    lexer_module.limpiar_errores()
                    parser_module.limpiar_errores_sintacticos()
                    parser_module.limpiar_tabla_simbolos()
                    interpreter.output = []

                    try:
                        lexer.input(codigo)
                        print("\n📝 TOKENS ENCONTRADOS:")
                        tokens_mostrados = 0
                        for token in lexer:
                            print(f"   {token.type:15} | '{token.value}' | Línea {token.lineno}")
                            tokens_mostrados += 1
                        if tokens_mostrados == 0:
                            print("   (No se encontraron tokens)")

                        if lexer_module.errores_lexicos:
                            print("\n❌ ERRORES LÉXICOS:")
                            for error in lexer_module.errores_lexicos:
                                print(f"   Línea {error['linea']}, Columna {error['columna']}: {error['mensaje']}")

                        lexer.input(codigo)
                        resultado = parser.parse(codigo, lexer=lexer)

                        if parser_module.errores_sintacticos:
                            print("\n❌ ERRORES SINTÁCTICOS:")
                            for error in parser_module.errores_sintacticos:
                                if error['linea'] != 'EOF':
                                    print(f"   Línea {error['linea']}: {error['mensaje']}")
                                else:
                                    print(f"   {error['mensaje']}")
                        else:
                            print("\n✅ ANÁLISIS SINTÁCTICO: CORRECTO")

                            if resultado:
                                print("\n📊 ÁRBOL SINTÁCTICO:")
                                print(program_to_string(resultado))

                                print("\n🚀 EJECUTANDO PROGRAMA:")
                                print("─" * 30)
                                for stmt in resultado.statements:
                                    interpreter._execute_statement(stmt)

                                if interpreter.output:
                                    print("\n📢 SALIDA DEL PROGRAMA:")
                                    for salida in interpreter.output:
                                        print(f"   {salida}")
                                    interpreter.output = []
                                else:
                                    print("   (Programa ejecutado sin salida)")

                        print("\n📋 TABLA DE SÍMBOLOS:")
                        if parser_module.tabla_simbolos.symbols:
                            print(parser_module.tabla_simbolos)
                        else:
                            print("   (No hay símbolos registrados)")

                    except Exception as e:
                        print(f"❌ Error inesperado: {e}")

                    continue

                elif comando == 'c':
                    buffer = []
                    print("\n   🧹 Buffer de código limpiado")
                    continue

                elif comando == 'cl':
                    limpiar_pantalla()
                    mostrar_encabezado()
                    if buffer:
                        print("\n📋 CÓDIGO ACTUAL EN BUFFER:")
                        for i, line in enumerate(buffer, 1):
                            print(f"   {i:2d} | {line}")
                    continue

                elif comando == 'l':
                    if not buffer:
                        print("\n   📋 Buffer vacío")
                    else:
                        print("\n📋 CÓDIGO ACTUAL EN BUFFER:")
                        print("─" * 40)
                        for i, line in enumerate(buffer, 1):
                            print(f"   {i:2d} | {line}")
                    continue

                elif comando == 'v':
                    print("\n📋 VARIABLES DECLARADAS:")
                    if interpreter.symbol_table.symbols:
                        for name, info in interpreter.symbol_table.symbols.items():
                            print(f"   • {name} = {info.value}")
                    else:
                        print("   (No hay variables declaradas)")
                    continue

                elif comando == 'help':
                    print("""
    ╔══════════════════════════════════════════════════════════════════════════════╗
    ║                              COMANDOS BASHLANG                               ║
    ╠══════════════════════════════════════════════════════════════════════════════╣
    ║                                                                              ║
    ║  🔧 COMANDOS ESPECIALES:                                                     ║
    ║     :m      → Ejecutar el código escrito en el buffer                        ║
    ║     :c      → Limpiar el buffer de código                                    ║
    ║     :l      → Mostrar el código actual en el buffer                          ║
    ║     :v      → Mostrar todas las variables declaradas                         ║
    ║     :cl     → Limpiar la pantalla (mantiene el encabezado)                   ║
    ║     :help   → Mostrar esta ayuda                                             ║
    ║     :exit   → Salir del modo interactivo                                     ║
    ║                                                                              ║
    ╚══════════════════════════════════════════════════════════════════════════════╝
    """)
                    continue

                elif comando in ['exit', 'q']:
                    print("\n👋 Saliendo del modo interactivo...")
                    return

                else:
                    print(f"\n   ⚠️ Comando desconocido: :{comando}. Usa :help para ver comandos disponibles.")
                    continue

            if not linea.strip():
                continue

            buffer.append(linea)

        except KeyboardInterrupt:
            print("\n\n👋 Saliendo del modo interactivo...")
            return
        except EOFError:
            return


def analizar_contenido_archivo(filename):
    """Función que analiza el contenido de un archivo"""
    lexer_module.limpiar_errores()
    parser_module.limpiar_errores_sintacticos()
    parser_module.limpiar_tabla_simbolos()

    print("\n" + "=" * 70)
    print(f"📁 ANALIZANDO: {filename}")
    print("=" * 70)

    try:
        with open(filename, 'r', encoding='utf-8') as file:
            codigo = file.read()

        print("\n📄 CÓDIGO FUENTE:")
        print("-" * 50)
        print(codigo)
        print("-" * 50)

        print("\n📝 ANÁLISIS LÉXICO")
        print("-" * 50)
        lexer.input(codigo)

        tokens_encontrados = []
        for token in lexer:
            tokens_encontrados.append(token)
            print(f"  Token: {token.type:15} | Valor: {str(token.value):15} | Línea: {token.lineno}")

        if lexer_module.errores_lexicos:
            print("\n❌ ERRORES LÉXICOS:")
            for error in lexer_module.errores_lexicos:
                print(f"  Línea {error['linea']}, Columna {error['columna']}: {error['mensaje']}")
        else:
            print(f"\n✅ No se encontraron errores léxicos. Total tokens: {len(tokens_encontrados)}")

        print("\n📚 ANÁLISIS SINTÁCTICO")
        print("-" * 50)

        lexer.input(codigo)
        resultado = parser.parse(codigo, lexer=lexer)

        if parser_module.errores_sintacticos:
            print("❌ ERRORES SINTÁCTICOS:")
            for error in parser_module.errores_sintacticos:
                if error['linea'] != 'EOF':
                    print(f"  Línea {error['linea']}: {error['mensaje']}")
                else:
                    print(f"  {error['mensaje']}")
        else:
            print("✅ No se encontraron errores sintácticos")
            if resultado:
                print(f"\n📊 ÁRBOL SINTÁCTICO GENERADO:")
                print("-" * 50)
                print(program_to_string(resultado))

                print("\n" + "-" * 50)
                respuesta = input("¿Deseas ejecutar el programa? (s/n): ").lower()
                if respuesta in ['s', 'si', 'sí', 'y', 'yes']:
                    print("\n🚀 EJECUTANDO PROGRAMA:")
                    print("-" * 50)
                    interpreter = Interpreter()
                    salida = interpreter.interpret(resultado)
                    if salida:
                        print(salida)
                    else:
                        print("(Programa ejecutado sin salida)")

        print("\n📋 TABLA DE SÍMBOLOS")
        print("-" * 50)
        print(parser_module.tabla_simbolos)

        print("\n📊 RESUMEN")
        print("-" * 50)
        errores_totales = len(lexer_module.errores_lexicos) + len(parser_module.errores_sintacticos)
        if errores_totales == 0:
            print("✅ COMPILACIÓN EXITOSA - Sin errores")
        else:
            print(f"❌ COMPILACIÓN CON ERRORES - {errores_totales} errores encontrados")
            print(f"   • Errores léxicos: {len(lexer_module.errores_lexicos)}")
            print(f"   • Errores sintácticos: {len(parser_module.errores_sintacticos)}")

        return errores_totales == 0

    except FileNotFoundError:
        print(f"❌ Error: No se encontró el archivo '{filename}'")
        return False
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        return False


def analizar_archivo():
    """Menú para seleccionar un archivo y analizarlo"""
    limpiar_pantalla()
    mostrar_encabezado()

    print("\n" + "═" * 70)
    print("                    📁 ANALIZAR ARCHIVO .BASHLANG")
    print("═" * 70)

    print("\n📂 ARCHIVOS DISPONIBLES EN tests/valid/:")
    archivos_valid = []
    for i in range(1, 6):
        filename = os.path.join(RUTA_BASE, "tests", "valid", f"ejemplo{i}.bashlang")
        if os.path.exists(filename):
            archivos_valid.append(filename)
            print(f"   {len(archivos_valid)}. ejemplo{i}.bashlang")

    print("\n📂 ARCHIVOS DISPONIBLES EN tests/invalid/:")
    archivos_invalid = []
    for i in range(1, 6):
        filename = f"tests/invalid/error{i}.bashlang"
        if os.path.exists(filename):
            archivos_invalid.append(filename)
            print(f"   {len(archivos_valid) + len(archivos_invalid) + 1}. error{i}.bashlang")

    print("\n📂 OPCIÓN ESPECIAL:")
    print(f"   0. Ingresar ruta manualmente")

    try:
        opcion = int(input("\n📌 Selecciona un archivo (número): "))

        if 1 <= opcion <= len(archivos_valid):
            filename = archivos_valid[opcion - 1]
        elif len(archivos_valid) < opcion <= len(archivos_valid) + len(archivos_invalid):
            idx = opcion - len(archivos_valid) - 1
            filename = archivos_invalid[idx]
        elif opcion == 0:
            filename = input("📌 Ingresa la ruta del archivo: ")
        else:
            print("❌ Opción inválida")
            input("\nPresiona Enter para continuar...")
            return

        analizar_contenido_archivo(filename)

    except ValueError:
        print("❌ Opción inválida")

    input("\n📌 Presiona Enter para continuar...")


def ejecutar_pruebas():
    """Ejecuta todas las pruebas (5 válidas + 5 inválidas)"""
    limpiar_pantalla()
    mostrar_encabezado()

    print("\n" + "═" * 70)
    print("                    🧪 EJECUTANDO PRUEBAS")
    print("═" * 70)

    resultados = []

    # Probar programas válidos
    print("\n" + "─" * 70)
    print("✅ PROGRAMAS VÁLIDOS (5)")
    print("─" * 70)

    for i in range(1, 6):
        filename = f"tests/valid/ejemplo{i}.bashlang"
        if os.path.exists(filename):
            print(f"\n📁 {filename}")
            print("─" * 50)

            lexer_module.limpiar_errores()
            parser_module.limpiar_errores_sintacticos()
            parser_module.limpiar_tabla_simbolos()

            try:
                with open(filename, 'r', encoding='utf-8') as file:
                    codigo = file.read()

                # Pasada 1: léxico
                lexer.input(codigo)
                tokens = list(lexer)

                # Pasada 2: parser con lexer fresco
                lexer.input(codigo)
                resultado = parser.parse(codigo, lexer=lexer)

                if lexer_module.errores_lexicos or parser_module.errores_sintacticos:
                    print(f"❌ FALLÓ - Errores encontrados")
                    for error in lexer_module.errores_lexicos:
                        print(f"   - Léxico: {error['mensaje']} (Línea {error['linea']})")
                    for error in parser_module.errores_sintacticos:
                        print(f"   - Sintáctico: {error['mensaje']} (Línea {error['linea']})")
                    resultados.append(("valid", i, False, lexer_module.errores_lexicos, parser_module.errores_sintacticos))
                else:
                    print(f"✅ PASÓ - Análisis correcto")
                    print(f"   Tokens: {len(tokens)}")
                    resultados.append(("valid", i, True, [], []))
                    if resultado and len(resultado.statements) > 0:
                        print(f"   Instrucciones: {len(resultado.statements)}")

            except Exception as e:
                print(f"❌ Error: {e}")
                resultados.append(("valid", i, False, [], []))
        else:
            print(f"⚠️ No se encontró: {filename}")
            resultados.append(("valid", i, False, [], []))

    # Probar programas con errores
    print("\n" + "─" * 70)
    print("❌ PROGRAMAS CON ERRORES (5)")
    print("─" * 70)

    for i in range(1, 6):
        filename = f"tests/invalid/error{i}.bashlang"
        if os.path.exists(filename):
            print(f"\n📁 {filename}")
            print("─" * 50)

            lexer_module.limpiar_errores()
            parser_module.limpiar_errores_sintacticos()
            parser_module.limpiar_tabla_simbolos()

            try:
                with open(filename, 'r', encoding='utf-8') as file:
                    codigo = file.read()

                # Pasada 1: léxico (captura errores léxicos)
                lexer.input(codigo)
                tokens = list(lexer)

                # Pasada 2: parser con lexer fresco (captura errores sintácticos)
                lexer.input(codigo)
                resultado = parser.parse(codigo, lexer=lexer)

                if lexer_module.errores_lexicos or parser_module.errores_sintacticos:
                    print(f"✅ PASÓ (Error detectado correctamente)")
                    print(f"   Errores léxicos: {len(lexer_module.errores_lexicos)}")
                    print(f"   Errores sintácticos: {len(parser_module.errores_sintacticos)}")
                    resultados.append(("invalid", i, True, lexer_module.errores_lexicos, parser_module.errores_sintacticos))

                    for error in lexer_module.errores_lexicos:
                        print(f"   - Léxico: {error['mensaje']} (Línea {error['linea']})")
                    for error in parser_module.errores_sintacticos:
                        if error['linea'] != 'EOF':
                            print(f"   - Sintáctico: {error['mensaje']} (Línea {error['linea']})")
                else:
                    print(f"❌ FALLÓ - Debería tener errores pero no se detectaron")
                    resultados.append(("invalid", i, False, [], []))

            except Exception as e:
                print(f"❌ Error: {e}")
                resultados.append(("invalid", i, False, [], []))
        else:
            print(f"⚠️ No se encontró: {filename}")
            resultados.append(("invalid", i, False, [], []))

    # Mostrar resumen
    print("\n" + "═" * 70)
    print("                    📊 RESUMEN DE PRUEBAS")
    print("═" * 70)

    valid_passed = sum(1 for r in resultados if r[0] == "valid" and r[2])
    invalid_passed = sum(1 for r in resultados if r[0] == "invalid" and r[2])

    print(f"""
    ┌─────────────────────────────────────────────────────────────────────┐
    │  ✅ Programas válidos:     {valid_passed}/5 pasaron                                 │
    │  ✅ Programas inválidos:   {invalid_passed}/5 pasaron                               │
    │  📊 Total:                 {valid_passed + invalid_passed}/10 correctos            │
    └─────────────────────────────────────────────────────────────────────┘
    """)

    if valid_passed == 5 and invalid_passed == 5:
        print("🎉 ¡TODAS LAS PRUEBAS PASARON EXITOSAMENTE!")
    else:
        print("⚠️ Algunas pruebas fallaron. Revisa los resultados arriba.")

    input("\n📌 Presiona Enter para continuar...")


def program_to_string(program, indent=0):
    """Convierte el programa a una representación en string"""
    if not program:
        return ""

    resultado = []
    for i, stmt in enumerate(program.statements):
        es_ultimo = (i == len(program.statements) - 1)
        prefijo = "└── " if es_ultimo else "├── "
        resultado.append("  " * indent + prefijo + stmt_to_string(stmt, indent + 1))
    return "\n".join(resultado)


def stmt_to_string(stmt, indent=0):
    """Convierte un statement a string"""
    if isinstance(stmt, VariableDeclaration):
        return f"VariableDeclaration: {stmt.name} = {expr_to_string(stmt.value)}"
    elif isinstance(stmt, EchoStatement):
        return f"EchoStatement: {expr_to_string(stmt.expression)}"
    elif isinstance(stmt, IfStatement):
        return f"IfStatement: condition={expr_to_string(stmt.condition)}"
    elif isinstance(stmt, WhileStatement):
        return f"WhileStatement: condition={expr_to_string(stmt.condition)}"
    elif isinstance(stmt, ForStatement):
        return f"ForStatement: {stmt.variable} in {stmt.start}..{stmt.end}"
    elif isinstance(stmt, FunctionDeclaration):
        params = ", ".join(stmt.parameters) if stmt.parameters else ""
        return f"FunctionDeclaration: {stmt.name}({params})"
    elif isinstance(stmt, ReturnStatement):
        return f"ReturnStatement: {expr_to_string(stmt.value)}"
    elif isinstance(stmt, ReadStatement):
        return f"ReadStatement: {stmt.variable}"
    elif isinstance(stmt, Block):
        return "Block"
    else:
        return str(stmt.__class__.__name__)


def expr_to_string(expr):
    """Convierte una expresión a string"""
    if isinstance(expr, BinaryOperation):
        return f"({expr_to_string(expr.left)} {expr.operator.value} {expr_to_string(expr.right)})"
    elif isinstance(expr, NumberLiteral):
        return str(expr.value)
    elif isinstance(expr, StringLiteral):
        return f'"{expr.value}"'
    elif isinstance(expr, VariableReference):
        return expr.name
    elif isinstance(expr, FunctionCall):
        args = ", ".join(expr_to_string(arg) for arg in expr.arguments)
        return f"{expr.name}({args})"
    else:
        return str(expr)


def ver_ultimos_resultados():
    """Muestra la tabla de símbolos y errores de la última ejecución"""
    limpiar_pantalla()
    mostrar_encabezado()

    print("\n" + "═" * 70)
    print("                    📊 TABLA DE SÍMBOLOS Y ERRORES")
    print("═" * 70)

    print("\n📋 TABLA DE SÍMBOLOS:")
    print(parser_module.tabla_simbolos)

    print("\n📋 ERRORES LÉXICOS:")
    if lexer_module.errores_lexicos:
        for error in lexer_module.errores_lexicos:
            print(f"   • {error['mensaje']} (Línea {error['linea']}, Columna {error['columna']})")
    else:
        print("   No hay errores léxicos registrados")

    print("\n📋 ERRORES SINTÁCTICOS:")
    if parser_module.errores_sintacticos:
        for error in parser_module.errores_sintacticos:
            if error['linea'] != 'EOF':
                print(f"   • {error['mensaje']} (Línea {error['linea']})")
            else:
                print(f"   • {error['mensaje']}")
    else:
        print("   No hay errores sintácticos registrados")

    input("\n📌 Presiona Enter para continuar...")


def main():
    while True:
        limpiar_pantalla()
        mostrar_encabezado()
        mostrar_menu_principal()

        try:
            opcion = input("\n📌 Selecciona una opción (1-7): ")

            if opcion == '1':
                modo_interactivo()
            elif opcion == '2':
                analizar_archivo()
            elif opcion == '3':
                ejecutar_pruebas()
            elif opcion == '4':
                mostrar_ejemplos_sintaxis()
            elif opcion == '5':
                ver_ultimos_resultados()
            elif opcion == '6':
                mostrar_documentacion()
            elif opcion == '7':
                limpiar_pantalla()
                print("""
    ╔══════════════════════════════════════════════════════════════════════════════╗
    ║                                                                              ║
    ║                         👋 GRACIAS POR USAR BASHLANG                         ║
    ║                                                                              ║
    ║                     ¡Hasta luego! - Compiladores                             ║
    ║                                                                              ║
    ╚══════════════════════════════════════════════════════════════════════════════╝
                """)
                sys.exit(0)
            else:
                print("❌ Opción inválida. Selecciona 1-7")
                input("\nPresiona Enter para continuar...")

        except KeyboardInterrupt:
            print("\n\n👋 ¡Hasta luego!")
            sys.exit(0)
        except Exception as e:
            print(f"❌ Error: {e}")
            input("\nPresiona Enter para continuar...")


if __name__ == "__main__":
    main()
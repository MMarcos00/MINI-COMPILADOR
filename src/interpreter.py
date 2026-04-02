"""Intérprete para ejecutar código BashLang"""

from src.ast import *
from src.symbol_table import SymbolTable, SymbolInfo


class Interpreter:
    """Ejecuta el AST de BashLang"""

    def __init__(self):
        self.symbol_table = SymbolTable()
        self.functions = {}  # Almacena funciones
        self.output = []  # Almacena salida para mostrar

    def interpret(self, program):
        """Ejecuta un programa completo"""
        self.output = []
        for statement in program.statements:
            self._execute_statement(statement)
        return "\n".join(self.output)

    def _execute_statement(self, stmt):
        """Ejecuta una instrucción"""
        if isinstance(stmt, VariableDeclaration):
            value = self._evaluate_expression(stmt.value)
            self.symbol_table.add_symbol(stmt.name, 'variable', value, 0, 0)

        elif isinstance(stmt, EchoStatement):
            value = self._evaluate_expression(stmt.expression)
            self.output.append(str(value))

        elif isinstance(stmt, IfStatement):
            condition = self._evaluate_expression(stmt.condition)
            if self._is_truthy(condition):
                self._execute_block(stmt.then_block)
            elif stmt.else_block:
                self._execute_block(stmt.else_block)

        elif isinstance(stmt, WhileStatement):
            while self._is_truthy(self._evaluate_expression(stmt.condition)):
                self._execute_block(stmt.body)

        elif isinstance(stmt, ForStatement):
            for i in range(stmt.start, stmt.end + 1):
                self.symbol_table.add_symbol(stmt.variable, 'variable', i, 0, 0)
                self._execute_block(stmt.body)

        elif isinstance(stmt, FunctionDeclaration):
            self.functions[stmt.name] = stmt

        elif isinstance(stmt, ReturnStatement):
            # En una implementación completa, esto debería manejar returns
            pass

        elif isinstance(stmt, ReadStatement):
            valor = input(f"{stmt.variable}: ")
            self.symbol_table.add_symbol(stmt.variable, 'variable', valor, 0, 0)

        elif isinstance(stmt, ExpressionStatement):
            # Ejecutar expresión (como asignaciones)
            self._evaluate_expression(stmt.expression)

        elif isinstance(stmt, Block):
            self._execute_block(stmt)

    def _execute_block(self, block):
        """Ejecuta un bloque de instrucciones"""
        for stmt in block.statements:
            self._execute_statement(stmt)

    def _evaluate_expression(self, expr):
        """Evalúa una expresión"""
        if isinstance(expr, NumberLiteral):
            return expr.value

        elif isinstance(expr, StringLiteral):
            return expr.value

        elif isinstance(expr, VariableReference):
            symbol = self.symbol_table.get_symbol(expr.name)
            if symbol:
                return symbol.value
            return None

        elif isinstance(expr, BinaryOperation):
            left = self._evaluate_expression(expr.left)
            right = self._evaluate_expression(expr.right)

            if expr.operator == BinaryOperator.PLUS:
                # Si es string, concatenar
                if isinstance(left, str) or isinstance(right, str):
                    return str(left) + str(right)
                return left + right
            elif expr.operator == BinaryOperator.MINUS:
                return left - right
            elif expr.operator == BinaryOperator.TIMES:
                return left * right
            elif expr.operator == BinaryOperator.DIVIDE:
                return left / right if right != 0 else 0
            elif expr.operator == BinaryOperator.MOD:
                return left % right
            elif expr.operator == BinaryOperator.EQ:
                return left == right
            elif expr.operator == BinaryOperator.NE:
                return left != right
            elif expr.operator == BinaryOperator.GT:
                return left > right
            elif expr.operator == BinaryOperator.LT:
                return left < right
            elif expr.operator == BinaryOperator.GE:
                return left >= right
            elif expr.operator == BinaryOperator.LE:
                return left <= right
            elif expr.operator == BinaryOperator.AND:
                return left and right
            elif expr.operator == BinaryOperator.OR:
                return left or right

        elif isinstance(expr, UnaryOperation):
            operand = self._evaluate_expression(expr.operand)
            if expr.operator == UnaryOperator.NOT:
                return not operand

        elif isinstance(expr, FunctionCall):
            if expr.name in self.functions:
                func = self.functions[expr.name]
                # Guardar contexto actual
                old_symbols = self.symbol_table
                # Crear nuevo ámbito
                self.symbol_table = SymbolTable()
                # Agregar parámetros
                for i, param in enumerate(func.parameters):
                    arg_value = self._evaluate_expression(expr.arguments[i])
                    self.symbol_table.add_symbol(param, 'variable', arg_value, 0, 0)
                # Ejecutar función
                self._execute_block(func.body)
                # Restaurar contexto
                self.symbol_table = old_symbols
            return None

        return None

    def _is_truthy(self, value):
        """Determina si un valor es verdadero"""
        if isinstance(value, bool):
            return value
        if isinstance(value, (int, float)):
            return value != 0
        if isinstance(value, str):
            return len(value) > 0
        return value is not None
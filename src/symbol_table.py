from dataclasses import dataclass
from typing import Dict, Any, Optional


@dataclass
class SymbolInfo:
    name: str
    type: str
    value: Any
    line: int
    column: int


class SymbolTable:
    def __init__(self):
        self.symbols: Dict[str, SymbolInfo] = {}

    def add_symbol(self, name: str, type: str, value: Any, line: int, column: int):
        self.symbols[name] = SymbolInfo(name, type, value, line, column)

    def get_symbol(self, name: str) -> Optional[SymbolInfo]:
        return self.symbols.get(name)

    def contains(self, name: str) -> bool:
        return name in self.symbols

    def __str__(self):
        if not self.symbols:
            return "  (vacía)"

        result = []
        result.append("┌────────────────────┬──────────┬─────────────────┬──────────────┐")
        result.append("│ Nombre             │ Tipo     │ Valor           │ Posición     │")
        result.append("├────────────────────┼──────────┼─────────────────┼──────────────┤")
        for sym in self.symbols.values():
            result.append(f"│ {sym.name:<18} │ {sym.type:<8} │ {str(sym.value):<15} │ {sym.line}:{sym.column:<6} │")
        result.append("└────────────────────┴──────────┴─────────────────┴──────────────┘")
        return "\n".join(result)

    def to_dict(self):
        return {name: {'tipo': info.type, 'valor': info.value, 'linea': info.line, 'columna': info.column}
                for name, info in self.symbols.items()}
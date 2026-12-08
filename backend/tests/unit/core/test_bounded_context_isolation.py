"""Fitness Function arquitetural: garante isolamento entre Bounded Contexts.

Impede que qualquer módulo em ``src/contexts/<ctx_a>/`` importe camadas internas
(``repositories`` ou ``database``) de outro contexto ``src/contexts/<ctx_b>/``.
"""

from __future__ import annotations

import ast
import importlib
from pathlib import Path

from src.core.database.base_model import Base

CONTEXTS_ROOT = Path(__file__).resolve().parents[3] / "src" / "contexts"
FORBIDDEN_INTERNAL_LAYERS = frozenset({"repositories", "database"})


def _extract_imported_modules(file_path: Path) -> list[tuple[int, str]]:
    """Extrai (linha, modulo) de todas as instruções import/from via AST."""
    source = file_path.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(file_path))
    imports: list[tuple[int, str]] = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append((node.lineno, alias.name))
        elif isinstance(node, ast.ImportFrom) and node.module:
            imports.append((node.lineno, node.module))

    return imports


def _find_cross_context_violations() -> list[str]:
    """Varre todos os bounded contexts e coleta violações de encapsulamento."""
    violations: list[str] = []

    for py_file in sorted(CONTEXTS_ROOT.rglob("*.py")):
        rel_parts = py_file.relative_to(CONTEXTS_ROOT).parts
        if len(rel_parts) < 2:
            continue
        owner_context = rel_parts[0]

        for lineno, module_name in _extract_imported_modules(py_file):
            parts = module_name.split(".")
            if len(parts) < 4:
                continue
            if parts[0] != "src" or parts[1] != "contexts":
                continue

            target_context = parts[2]
            target_layer = parts[3]

            if target_context != owner_context and target_layer in FORBIDDEN_INTERNAL_LAYERS:
                rel_path = py_file.relative_to(CONTEXTS_ROOT.parents[1])
                violations.append(
                    f"{rel_path}:{lineno} ({owner_context}) importa camada interna "
                    f"'{target_layer}' de '{target_context}': {module_name}"
                )

    return violations


def test_bounded_contexts_do_not_import_external_repositories_or_database() -> None:
    """Garante zero acoplamento direto a repositories/database de outros contextos."""
    violations = _find_cross_context_violations()
    assert not violations, (
        "Violações de fronteira entre Bounded Contexts detectadas:\n" + "\n".join(violations)
    )


def _find_cross_context_foreign_keys() -> list[str]:
    """Inspeciona modelos SQLAlchemy para impedir ForeignKeys entre Bounded Contexts."""
    for models_file in sorted(CONTEXTS_ROOT.glob("*/database/models.py")):
        ctx_name = models_file.relative_to(CONTEXTS_ROOT).parts[0]
        importlib.import_module(f"src.contexts.{ctx_name}.database.models")

    table_to_context: dict[str, str] = {}
    for mapper in Base.registry.mappers:
        module_parts = mapper.class_.__module__.split(".")
        if len(module_parts) >= 3 and module_parts[0] == "src" and module_parts[1] == "contexts":
            table_to_context[mapper.local_table.name] = module_parts[2]

    violations: list[str] = []
    for table_name, owner_context in sorted(table_to_context.items()):
        table = Base.metadata.tables.get(table_name)
        if table is None:
            continue
        for fk in table.foreign_keys:
            target_table = fk.column.table.name
            target_context = table_to_context.get(target_table)
            if target_context and target_context != owner_context:
                violations.append(
                    f"{table_name}.{fk.parent.name} ({owner_context}) possui ForeignKey "
                    f"para {target_table}.{fk.column.name} ({target_context})"
                )

    return violations


def test_bounded_contexts_do_not_declare_cross_context_foreign_keys() -> None:
    """Garante zero chaves estrangeiras físicas cruzando fronteiras de Bounded Contexts."""
    violations = _find_cross_context_foreign_keys()
    assert not violations, (
        "Chaves estrangeiras cruzadas entre Bounded Contexts detectadas:\n" + "\n".join(violations)
    )

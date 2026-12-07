"""Fitness Function arquitetural: garante isolamento entre Bounded Contexts.

Impede que qualquer módulo em ``src/contexts/<ctx_a>/`` importe camadas internas
(``repositories`` ou ``database``) de outro contexto ``src/contexts/<ctx_b>/``.
"""

from __future__ import annotations

import ast
from pathlib import Path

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

"""Health checker offline para integracoes de API."""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ApiCheck:
    """Resultado bruto de uma checagem de API."""

    name: str
    status_code: int
    response_ms: int
    error_rate: float


@dataclass(frozen=True)
class ApiHealth:
    """Classificacao de saude da integracao."""

    check: ApiCheck
    level: str
    action: str


def load_checks(path: Path) -> list[ApiCheck]:
    """Carrega checagens simuladas em JSON."""

    data = json.loads(path.read_text(encoding="utf-8"))
    return [ApiCheck(item["name"], int(item["status_code"]), int(item["response_ms"]), float(item["error_rate"])) for item in data]


def classify_health(check: ApiCheck) -> str:
    """Classifica saude com base em status, latencia e taxa de erro."""

    if check.status_code >= 500 or check.error_rate >= 0.15:
        return "critico"
    if check.status_code >= 400 or check.response_ms > 1000 or check.error_rate >= 0.08:
        return "atencao"
    return "saudavel"


def recommend_action(level: str) -> str:
    """Sugere acao operacional."""

    if level == "critico":
        return "Escalar incidente e comunicar area responsavel."
    if level == "atencao":
        return "Monitorar tendencia e revisar limites operacionais."
    return "Manter monitoramento regular."


def analyze_checks(checks: list[ApiCheck]) -> list[ApiHealth]:
    """Analisa todas as checagens."""

    return [ApiHealth(check, classify_health(check), recommend_action(classify_health(check))) for check in checks]


def build_report(health_items: list[ApiHealth]) -> str:
    """Gera relatorio Markdown."""

    lines = [
        "# Relatorio de Saude de APIs",
        "",
        f"- Integracoes avaliadas: {len(health_items)}",
        f"- Criticas: {sum(1 for item in health_items if item.level == 'critico')}",
        "",
        "| Integracao | Status | Latencia | Erro | Nivel | Acao |",
        "|---|---:|---:|---:|---|---|",
    ]
    for item in health_items:
        lines.append(
            f"| {item.check.name} | {item.check.status_code} | {item.check.response_ms}ms | "
            f"{item.check.error_rate:.1%} | {item.level} | {item.action} |"
        )
    return "\n".join(lines) + "\n"


def parse_arguments() -> argparse.Namespace:
    """Configura argumentos do CLI."""

    parser = argparse.ArgumentParser(description="Analisa saude de integracoes.")
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    return parser.parse_args()


def main() -> None:
    """Executa checagem offline."""

    args = parse_arguments()
    report = build_report(analyze_checks(load_checks(args.input)))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(report, encoding="utf-8")
    print(f"Relatorio gerado em: {args.output}")


if __name__ == "__main__":
    main()

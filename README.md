# API Integration Health Checker

Health checker offline para simular monitoramento de integracoes via API.

## Como executar

```bash
python src/api_health_checker.py --input data/checks.json --output reports/api_health_report.md
```

## Como testar

```bash
python -m unittest discover -s tests
```

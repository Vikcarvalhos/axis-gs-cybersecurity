# AXIS Space DevSecOps

Pipeline DevSecOps para proteção de telemetria espacial, Edge Computing e previsão de impactos globais em cadeia.

Diana Letícia de Souza Inocencio - RM553562
João Viktor Carvalho de Souza - RM552613
Victor Augusto Pereira dos Santos - RM553518

## Sobre o AXIS

O AXIS é uma plataforma de inteligência preditiva baseada em infraestrutura espacial. A solução utiliza satélites com capacidade de processamento local para coletar, filtrar e priorizar dados globais antes da transmissão para a Terra.

O projeto analisa eventos iniciais, como seca, enchente, crise energética ou crescimento de doenças, e estima impactos em cadeia sobre setores como agricultura, logística, saúde, energia e abastecimento.

## Objetivo do módulo DevSecOps

Integrar segurança ao ciclo de desenvolvimento do AXIS, com foco em:

- integridade de telemetria espacial;
- proteção de credenciais orbitais e tokens de base terrestre;
- análise de código Python;
- auditoria de dependências;
- segurança de imagens Docker;
- validação de manifestos Kubernetes/K3s;
- hardening de serviços executados em Edge Computing.

## Diferencial técnico

Diferente de um pipeline comum, este repositório inclui uma etapa específica de **Telemetry Integrity Check**, responsável por validar checksum e assinatura dos pacotes simulados de telemetria.

Essa etapa representa a preocupação do AXIS com a integridade dos dados transmitidos entre satélites e base terrestre.

## Estrutura

```text
.
├── .github/workflows/axis-security.yml
├── telemetry/
│   ├── telemetry_validator.py
│   ├── checksum_validation.py
│   ├── anomaly_detector.py
│   └── sample-data.json
├── infrastructure/
│   ├── k3s/
│   └── edge-node/
├── security/
├── diagrams/
├── docs/evidencias/
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

## Pipeline

```text
Developer -> GitHub -> Gitleaks -> Bandit -> pip-audit -> Telemetry Integrity Check -> Docker Build -> Trivy -> K3s Validation -> Deploy
```

## Controles implementados

| Controle | Ferramenta | Finalidade |
|---|---|---|
| Secret Scan | Gitleaks | Detectar chaves orbitais, tokens e segredos expostos |
| SAST | Bandit | Analisar scripts Python de telemetria |
| SCA | pip-audit | Auditar dependências do projeto |
| Telemetry Integrity | SHA-256 + HMAC | Validar integridade dos pacotes simulados |
| Container Scan | Trivy | Verificar vulnerabilidades da imagem Docker |
| K3s Hardening | RBAC + securityContext | Aplicar mínimo privilégio |

## Execução local

```bash
python telemetry/telemetry_validator.py --self-test
python telemetry/anomaly_detector.py
```

## Docker

```bash
docker build -t axis-telemetry-validator .
docker run axis-telemetry-validator
```

## Docker Compose

```bash
docker compose up --build
```

## Secrets esperados

```text
AXIS_TELEMETRY_SECRET
GROUND_STATION_TOKEN
ORBIT_API_KEY
```

## Evidências

As evidências ficam em:

```text
docs/evidencias
```

logs do Telemetry Integrity Check, scans e registros de correções realizadas.

## Projeto acadêmico

Projeto desenvolvido para a Global Solution FIAP 2026, com foco em DevSecOps aplicado a infraestrutura espacial, telemetria e Edge Computing.

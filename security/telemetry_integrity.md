# Integridade de Telemetria

O AXIS valida pacotes recebidos por checksum SHA-256 e assinatura HMAC. A validação evita que pacotes adulterados sejam aceitos pela base terrestre ou pelo serviço de forecast.

## Risco mitigado

Telemetria adulterada pode gerar previsão incorreta de impacto global em cadeia.

## Controle aplicado

- checksum SHA-256
- assinatura HMAC
- comparação segura com hmac.compare_digest
- teste automatizado no pipeline GitHub Actions

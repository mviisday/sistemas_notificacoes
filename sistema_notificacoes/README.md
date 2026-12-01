# Sistema de Gerenciamento de Notificações

Projeto acadêmico em Python que demonstra os padrões Factory Method (criacional)
e Adapter (estrutural), com canais E-mail, SMS e Push.

## Requisitos
- Python 3.9 ou superior
- Nenhuma biblioteca externa é necessária para executar a aplicação.

## Executar
Na pasta do projeto:
```bash
python src/main.py
```

## Executar testes
```bash
python -m unittest discover -s tests -v
```

## Estrutura
- `src/main.py`: domínio, provedores simulados, adapters, factories e serviço.
- `tests/test_notification.py`: testes automatizados.
- `docs/`: diagramas UML em PlantUML.
- `DOCUMENTACAO.pdf`: documentação técnica do projeto (gerada separadamente).

## Observação
Os provedores são simulados por `print` para fins de prova de conceito.
Em produção, as classes `LegacyEmailProvider`, `SmsGateway` e `PushPlatform`
seriam substituídas por integrações reais, com autenticação, tratamento de
exceções, logs, filas, retentativas e proteção de dados.

## Repositório
https://github.com/mviisday/sistema_de_gerenciamento_de_notifica-es.git

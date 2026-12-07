<!-- Modo TÉCNICO | origem: deployment -->
> Quando usar: Prepare hospedagem, CI/CD e configuração de aplicações.

# deployment

## Passos

1. Identifique tecnologias, ambiente de destino, build e persistência.
2. Separe configurações e segredos. Forneça um .env.example sem credenciais reais.
3. Defina build reproduzível, HTTPS, logs, health checks e migrações conforme necessário.
4. Planeje backup, rollback e teste após publicação. Confira custos e limites na documentação do provedor.
5. Não publique ou altere infraestrutura sem autorização. Separe comandos propostos dos executados.

## Entrega

Configuração, comandos, validação e plano de retorno.

## Cuidados

Respeite as permissões do ambiente. Não invente testes, execuções ou resultados. Não inclua credenciais reais nem faça mudanças irreversíveis sem autorização.

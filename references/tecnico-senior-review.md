<!-- Modo TÉCNICO | origem: senior-review -->
> Quando usar: Revise código, diffs e arquitetura com foco em correção, segurança e manutenção.

# senior-review

## Passos

1. Leia o diff e os contratos de entrada e saída. Examine quem usa as funções alteradas.
2. Procure erros reproduzíveis, condições de corrida, falhas de autorização e problemas nos dados.
3. Priorize por impacto e indique arquivo, linha, cenário e correção.
4. Separe defeitos confirmados de hipóteses e preferências de estilo.
5. Não edite em uma revisão somente leitura. Informe testes feitos e não feitos.

## Entrega

Achados por gravidade, riscos restantes e conclusão fundamentada.

## Cuidados

Respeite as permissões do ambiente. Não invente testes, execuções ou resultados. Não inclua credenciais reais nem faça mudanças irreversíveis sem autorização.

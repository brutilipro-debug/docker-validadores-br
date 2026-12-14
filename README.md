# validadores-br

Imagem Docker com uma CLI para validar e gerar CPF e CNPJ fictícios, incluindo o novo **CNPJ alfanumérico**. Feita para testes e desenvolvimento: todos os números gerados são fictícios.

## Uso

```bash
docker run --rm williamson2/validadores-br validar-cpf 529.982.247-25
docker run --rm williamson2/validadores-br validar-cnpj 11.222.333/0001-81
docker run --rm williamson2/validadores-br validar-cnpj 12.ABC.345/01DE-35
docker run --rm williamson2/validadores-br gerar-cpf
docker run --rm williamson2/validadores-br gerar-cnpj --alfanumerico
```

A saída da validação é `válido` ou `inválido`, com código de saída 0 ou 1, para uso direto em scripts e pipelines de CI.

Para gerar um número sem instalar nada, você pode [gerar CPF fictício válido para testes](https://utiliprobr.com/gerador-de-cpf) direto no navegador.

## Licença

MIT

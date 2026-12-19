# Algoritmos em Python

Projeto da Formação GitHub Certification da DIO. O programa reúne seis exercícios de lógica em um menu de terminal. Cada exercício pode ser executado várias vezes na mesma sessão.

## Como executar

Use Python 3.10 ou superior. O projeto usa apenas a biblioteca padrão. Abra o terminal na pasta que contém este arquivo e execute no Windows:

```powershell
py main.py
```

No Linux, macOS ou GitHub Codespaces, execute `python3 main.py`. Digite o número da opção, pressione Enter e responda a cada pergunta. Use 0 para sair.

| Opção | Exercício | Entradas em ordem | Resultado |
| --- | --- | --- | --- |
| 1 | Concatenar textos | `Git` e `Hub` | GitHub |
| 2 | Repetir texto | `Oi` e `3` | OiOiOi |
| 3 | Calculadora | `5`, `/`, `2` | 2.5 |
| 4 | Par ou ímpar | `-3` | ímpar |
| 5 | Média de três notas | `7,5`, `8`, `10` | 8,50 |
| 6 | Palíndromo | `A grama é amarga!` | É palíndromo |

## Organização e decisões

- `algoritmos.py` contém as funções de cálculo e texto. Separá-las do terminal permite testar diretamente cada resultado.
- `main.py` lê as entradas e apresenta os resultados. Se um valor for inválido, o programa explica o erro e volta ao menu.
- `test_algoritmos.py` usa `unittest` para verificar as funções e simular entradas pelo teclado.

A concatenação preserva os espaços digitados. A repetição aceita zero e limita a saída a 10.000 caracteres para evitar travar o terminal com uma entrada acidental.

A calculadora aceita soma, subtração, multiplicação e divisão. A divisão verifica o divisor antes de calcular. A paridade usa o resto da divisão por dois, inclusive para números negativos. Cada nota deve estar entre 0 e 10. A média é arredondada para duas casas apenas na exibição.

Para reconhecer um palíndromo, a função uniformiza maiúsculas e minúsculas, separa os acentos e mantém apenas letras e números. Assim, a frase do exemplo vira `agramaeamarga`. A função compara essa sequência com sua inversa e rejeita entradas que contenham apenas símbolos ou espaços.

## Testes

No Windows, use `py -m unittest -v`. No Codespaces, use `python3 -m unittest -v`. A versão inicial inclui 13 testes. A saída final esperada é `OK`.

## Prática com GitHub Copilot e Codespaces

1. Abra o repositório no GitHub e crie um Codespace na branch principal. Execute os testes antes de alterar o código.
2. Abra o arquivo de testes e faça este pedido ao Copilot Chat:

   > Sugira um teste com unittest para verificar se a função palindromo mantém os dígitos. Inclua um caso em que remover os dígitos mudaria o resultado. Explique por que o teste detectaria esse erro.

3. Confira a sugestão com `a1a2`. A resposta esperada é falsa, pois o inverso é `2a1a`. Se os dígitos fossem removidos, sobraria `aa` e o algoritmo retornaria verdadeiro.
4. Revise e adicione o teste à classe TestAlgoritmos. Execute a suíte novamente e registre neste README qual sugestão aceitou ou corrigiu e o resultado observado.
5. Salve as alterações com um commit e envie ao GitHub.

## Referência

[Repositório indicado no desafio da DIO, de Aline Antunes](https://github.com/alinealien/resolvendo-codigos-py-copilot). Esta é uma implementação independente.

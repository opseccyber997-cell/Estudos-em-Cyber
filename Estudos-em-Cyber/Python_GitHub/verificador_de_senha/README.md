# Verificador de Senhas

Um programa em Python que avalia a força de uma senha com base em regras simples e mostra o que falta para ela melhorar.

> Projeto de estudo, feito dentro dos meus estudos de cibersegurança. Ele **não** é uma ferramenta profissional.
> **Nunca digite senhas reais.** Use sempre senhas inventadas para testar.

## O que ele faz

1. Pede uma senha no terminal.
2. Verifica cinco regras:
   - ter **8 caracteres ou mais**;
   - ter pelo menos uma **letra maiúscula**;
   - ter pelo menos uma **letra minúscula**;
   - ter pelo menos um **número**;
   - ter pelo menos um **símbolo** (`!`, `@`, `#` ou `*`).
3. Soma os pontos (de 0 a 5) e classifica a senha:

   | Pontos | Classificação |
   |---|---|
   | 0 a 2 | Fraca |
   | 3 ou 4 | Média |
   | 5 | Forte |

4. Mostra **quais regras faltaram**.
5. Compara com uma lista de **senhas comuns**. Se a senha estiver na lista (sem diferenciar maiúsculas de minúsculas), ela vira **Fraca**, mesmo que passe nas cinco regras.

## Como rodar

Você precisa do Python 3 instalado.

```bash
python3 verificador.py
```

## Exemplos de uso

```text
Digite sua senha: Abcdefg1@
Sua senha é Forte!
```

```text
Digite sua senha: Abcdefgh1
Sua senha é Média!
Falta: Precisa pelo menos conter um símbolo (!, @, #, *)
```

```text
Digite sua senha: Senha123!
Sua senha é Fraca!
Sua senha é comum!
```

## Como eu testei

Rodei o programa com senhas inventadas e conferi o resultado esperado de cada uma:

| Senha de teste | Resultado | Observação |
|---|---|---|
| `abc` | Fraca | faltam tamanho, maiúscula, número e símbolo |
| `Abcdefgh1` | Média | falta só o símbolo |
| `Abcdefg1@` | Forte | passa nas cinco regras |
| `A1@b` | Média | tem de tudo, mas é curta |
| `Senha123!` | Fraca | passa nas regras, mas é comum |
| `sEnha123!` | Fraca | é comum, mesmo com letras trocadas |
| `admin123` | Fraca | senha comum |
| `12345678` | Fraca | senha comum |
| *(vazia)* | mensagem de aviso | o programa avisa e não quebra |

Durante os testes, encontrei e corrigi estes problemas:

- a lista de senhas comuns tinha uma variação com maiúscula e uma letra trocada, então algumas senhas comuns passavam sem aviso;
- o programa chegava a dizer "Forte" e "comum" ao mesmo tempo, porque a verificação estava escrita em dois lugares diferentes. A solução foi calcular `eh_comum` **uma vez** e usar a variável nos dois pontos.

## O que eu aprendi

- Guardar o resultado de cada regra em uma variável `True` ou `False`.
- Percorrer uma senha com `any(...)` e os métodos `.isupper()`, `.islower()` e `.isdigit()`.
- Usar `.lower()` para comparar sem se preocupar com maiúsculas e minúsculas.
- Usar uma lista como "lista de senhas comuns" e o operador `in`.
- Testar o programa com casos de borda (senha vazia, senha curta, senha comum) antes de dar o trabalho como pronto.

## Limitações

- A lista de senhas comuns é **pequena**. Uma lista real tem milhões de entradas.
- O programa **não sabe** se uma senha já vazou em algum incidente.
- As regras são simples. Uma senha longa e aleatória costuma ser melhor do que uma curta cheia de símbolos, e o programa não mede isso.
- A senha aparece na tela enquanto é digitada.
- Ele não guarda nem envia a senha para lugar nenhum.

## Próximos passos

- [ ] Separar cada regra em uma **função**.
- [ ] Ler as senhas comuns de um **arquivo de texto**.
- [ ] Esconder a digitação com o módulo `getpass`.
- [ ] Criar testes automáticos.
- [ ] Fazer um gerador de senhas fortes (módulo `secrets`).

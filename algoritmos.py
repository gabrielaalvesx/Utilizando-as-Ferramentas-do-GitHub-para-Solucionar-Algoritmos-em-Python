"""Funções independentes da interface de terminal."""
from unicodedata import normalize


def concatenar(a, b):
    return a + b


def repetir(texto, vezes):
    if vezes < 0:
        raise ValueError("A quantidade deve ser zero ou positiva.")
    if len(texto) * vezes > 10000:
        raise ValueError("O resultado ultrapassa 10.000 caracteres.")
    return texto * vezes


def calcular(a, operador, b):
    if operador == "+":
        return a + b
    if operador == "-":
        return a - b
    if operador == "*":
        return a * b
    if operador == "/":
        if b == 0:
            raise ValueError("Não é possível dividir por zero.")
        return a / b
    raise ValueError("Escolha +, -, * ou /.")


def paridade(numero):
    return "par" if numero % 2 == 0 else "ímpar"


def media(a, b, c):
    if not all(0 <= nota <= 10 for nota in (a, b, c)):
        raise ValueError("Digite notas de 0 a 10.")
    return (a + b + c) / 3


def palindromo(texto):
    # Decompor os acentos permite removê-los ao filtrar letras e números.
    caracteres = normalize("NFD", texto.casefold())
    limpo = "".join(c for c in caracteres if c.isalnum())
    if not limpo:
        raise ValueError("Inclua pelo menos uma letra ou número.")
    return limpo == limpo[::-1]

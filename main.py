from math import isfinite
import algoritmos as alg


def numero(pergunta, inteiro=False):
    entrada = input(pergunta).strip().replace(",", ".")
    try:
        valor = int(entrada) if inteiro else float(entrada)
    except ValueError:
        raise ValueError("Digite um inteiro." if inteiro else "Digite um número.") from None
    if not inteiro and not isfinite(valor):
        raise ValueError("Digite um número finito.")
    return valor


def executar(opcao):
    if opcao == "1":
        return alg.concatenar(input("Primeiro texto: "), input("Segundo texto: "))
    if opcao == "2":
        return alg.repetir(input("Texto: "), numero("Quantas vezes? ", True))
    if opcao == "3":
        a = numero("Primeiro número: ")
        op = input("Operação (+, -, *, /): ").strip()
        resultado = alg.calcular(a, op, numero("Segundo número: "))
        if not isfinite(resultado):
            raise ValueError("Resultado fora do intervalo numérico.")
        return resultado
    if opcao == "4":
        return alg.paridade(numero("Número inteiro: ", True))
    if opcao == "5":
        notas = [numero(f"Nota {i}: ") for i in range(1, 4)]
        return f"{alg.media(*notas):.2f}".replace(".", ",")
    if opcao == "6":
        return "É palíndromo" if alg.palindromo(input("Frase: ")) else "Não é palíndromo"
    raise ValueError("Escolha uma opção de 0 a 6.")


def main():
    while True:
        print("\n1. Concatenar textos   2. Repetir texto   3. Calculadora")
        print("4. Par ou ímpar        5. Média de notas  6. Palíndromo   0. Sair")
        opcao = input("Opção: ").strip()
        if opcao == "0":
            break
        try:
            print("Resultado:", executar(opcao))
        except ValueError as erro:
            print("Erro:", erro)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nPrograma encerrado.")

"""Exercícios iniciais de lógica em Python."""


def media(notas):
    if not notas:
        raise ValueError("A lista de notas não pode estar vazia")
    return sum(notas) / len(notas)


def situacao(notas, minimo=6.0):
    return "aprovado" if media(notas) >= minimo else "recuperação"


def maior_numero(numeros):
    if not numeros:
        raise ValueError("A lista não pode estar vazia")
    maior = numeros[0]
    for numero in numeros[1:]:
        if numero > maior:
            maior = numero
    return maior


def contar_vogais(texto):
    return sum(1 for letra in texto.lower() if letra in "aeiouáéíóúâêîôûãõ")


def fatorial(numero):
    if numero < 0:
        raise ValueError("Fatorial não existe para número negativo")
    resultado = 1
    for valor in range(2, numero + 1):
        resultado *= valor
    return resultado


def busca_linear(lista, procurado):
    for indice, valor in enumerate(lista):
        if valor == procurado:
            return indice
    return -1

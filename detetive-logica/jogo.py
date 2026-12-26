"""Detetive de Lógica: quem pegou a chave do laboratório?

O aluno investiga as pistas no menu e só acusa no final.
Conceitos: dicionário, função, laço while, condições (and/or/not).
"""

PISTAS = {
    "1": "Ana estava na biblioteca às 18h20, com a bibliotecária.",
    "2": "Bruno disse que estava em casa, mas ninguém confirma.",
    "3": "A câmera do corredor filmou Carla entrando na sala ao lado às 18h10 e saindo às 18h25.",
    "4": "Diego só chegou à escola às 18h40, depois do sumiço da chave (18h20).",
    "5": "A chave só podia ser pega por quem estava no prédio, sem álibi confirmado e fora da câmera às 18h20.",
}

SUSPEITOS = ["Ana", "Bruno", "Carla", "Diego"]


def investigar():
    vistas = set()
    while True:
        print("\n--- Pistas ---")
        for numero, texto in PISTAS.items():
            marca = " (já vista)" if numero in vistas else ""
            print(f"{numero}. Pista {numero}{marca}")
        print("0. Acusar um suspeito")
        escolha = input("Qual pista você quer ler? ").strip()
        if escolha == "0":
            return vistas
        if escolha in PISTAS:
            print("\n>", PISTAS[escolha])
            vistas.add(escolha)
        else:
            print("Opção inválida. Escolha um número do menu.")


def acusar(vistas):
    print("\n--- Suspeitos ---")
    for i, nome in enumerate(SUSPEITOS, start=1):
        print(f"{i}. {nome}")
    escolha = input("Quem pegou a chave? (número) ").strip()
    if not escolha.isdigit() or not 1 <= int(escolha) <= len(SUSPEITOS):
        print("Acusação inválida.")
        return
    acusado = SUSPEITOS[int(escolha) - 1]
    if acusado == "Bruno":
        print("\nCorreto! Bruno estava no prédio, sem álibi e fora da câmera.")
        print(f"Você leu {len(vistas)} de {len(PISTAS)} pistas antes de acusar.")
        if len(vistas) == len(PISTAS):
            print("Investigação completa: nota máxima de detetive.")
    else:
        print(f"\nNão foi {acusado}. Volte às pistas e teste cada suspeito contra a pista 5.")


def main():
    print("A chave do laboratório sumiu às 18h20. Quatro suspeitos, cinco pistas.")
    print("Leia as pistas, monte a tabela verdade na cabeça e só então acuse.")
    vistas = investigar()
    acusar(vistas)


if __name__ == "__main__":
    main()

contatos = [
    "Ana Silva - (11) 9999-1111",
    "Carlos Oliveira - (21) 8888-2222",
    "Fernanda Santos - (31) 7777-3333",
    "João Pereira - (41) 5555-4444",
    "Laura Costa - (61) 6666-4444",
    "Luiz Reis - (71) 7777-1111",
    "Guilherme Pereira - (81) 3333-4444",
    "Ana Clara - (91) 6666-9999"
]

# CORREÇÃO: aqui precisa chamar a função sort()
contatos.sort()

def buscar_contato(lista, alvo):
    primeiro = 0
    ultimo = len(lista) - 1
    alvo = alvo.lower()

    while primeiro <= ultimo: 
        central = (primeiro + ultimo) // 2
        nome, telefone = lista[central].split(" - ")
        nome_lower = nome.lower()  # normalização

        if nome_lower == alvo:
            return telefone
        
        elif nome_lower > alvo:
            ultimo = central - 1
        else:
            primeiro = central + 1

    return None

consulta = "s"

while consulta == "s":
    nome = input("Nome do contato: ").lower()
    telefone = buscar_contato(contatos, nome)

    if telefone is None:
        print(f"Telefone de {nome.title()} não encontrado.")
    else:
        print(f"Telefone de {nome.title()} é {telefone}.")

    consulta = input("Nova consulta [s/n]? ").lower()

print("Saindo...")

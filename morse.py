

codigo_morse = {
    "A": ".-",
    "B": "-...",
    "C": "-.-.",
    "D": "-..",
    "E": ".",
    "F": "..-.",
    "G": "--.",
    "H": "....",
    "I": "..",
    "J": ".---",
    "K": "-.-",
    "L": ".-..",
    "M": "--",
    "N": "-.",
    "O": "---",
    "P": ".--.",
    "Q": "--.-",
    "R": ".-.",
    "S": "...",
    "T": "-",
    "U": "..-",
    "V": "...-",
    "W": ".--",
    "X": "-..-",
    "Y": "-.--",
    "Z": "--..",
    "0": "-----",
    "1": ".----",
    "2": "..---",
    "3": "...--",
    "4": "....-",
    "5": ".....",
    "6": "-....",
    "7": "--...",
    "8": "---..",
    "9": "----."
}

mensagem = input("Digite uma mensagem: ")
mensagem = mensagem.upper()

for letra in mensagem:
    codigo = codigo_morse[letra]
    print(letra, "=", codigo)


mensagem = input("Digite uma mensagem: ")
mensagem = mensagem.upper()

mensagem_morse = ""

for letra in mensagem:
    codigo = codigo_morse[letra]
    mensagem_morse = mensagem_morse + codigo + " "

print("Mensagem em Morse:")
print(mensagem_morse)


mensagem = input("Digite uma mensagem: ")
mensagem = mensagem.upper()

mensagem_morse = ""

for letra in mensagem:
    codigo = codigo_morse[letra]
    mensagem_morse = mensagem_morse + codigo + " "

print("Mensagem em Morse:")
print(mensagem_morse)
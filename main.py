zeichenliste = [
    # Großbuchstaben
    'A','B','C','D','E','F','G','H','I','J','K','L','M',
    'N','O','P','Q','R','S','T','U','V','W','X','Y','Z',

    # Zahlen
    '0','1','2','3','4','5','6','7','8','9',

    # Satzzeichen
    '.', '?', '!'
]

def getInputFromUser(prompt: str):
    return input(prompt)

key = 2

while True:
    crypt = getInputFromUser("Schreibe v für Verschlüsselung und e für Entschlüsselung: ")

    if crypt in ('e', 'v'):
        break

    print("Bitte gib e oder v ein!")
key = int(input("Bitte geb den Schlüssel an: "))

if (crypt == "v"):
    word = input("Gebe das zu verschlüsselnde Wort ein: ")
    wordList = list(word.upper())
    encryptedList = []

    for char in wordList:
        idx = zeichenliste.index(char)
        encryptedList.append(zeichenliste[idx + key])

    encryptedWord = ''.join(encryptedList)
    print("Verschlüsseltes Wort: ", encryptedWord)
elif (crypt == "e"):
    encryptedWord = input("Bitte gebe die verschlüsselte Zeichenkette ein: ")
    encryptedList = list(encryptedWord.upper())
    wordList = []

    for char in encryptedList:
        idx = zeichenliste.index(char)
        wordList.append(zeichenliste[idx - key])

    word = ''.join(wordList)
    print(word)
else:
    print("Bitte gebe entweder e oder v ein!")

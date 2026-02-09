  meme_dict = {
              "CRINGE": "Algo vergonhoso ou constrangedor",
              "STALKEAR": "Investigar a vida de alguém online",
              "HEADSHOT": "Tiro na cabeça",
              "AURA": "Presença que é transmitida",
              "FLANQUEAR": "contornar ou avançar pelos lados de algo ou alguém"
              }
  
  word = input("Digite uma palavra moderna que você não entende (escreva todo a palavra em letras maiúsculas): ")
  
  if word in meme_dict.keys():
      # O que devemos fazer se a palavra for encontrada?
      print(meme_dict[word])
  else:
      # O que devemos fazer se a palavra não for encontrada?
      print("Palavra não encontrada")

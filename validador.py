def validador_senha(senha):
  tamanho = len(senha)
  tem_maiuscula = False
  for letra in senha :
     if letra.isupper():
        tem_maiuscula =True
  if tamanho >= 8 and tamanho <=70 and tem_maiuscula:
      return True
  else:
     return False
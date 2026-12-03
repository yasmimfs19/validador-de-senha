def validador_senha(senha):
  tamanho = len(senha)
  tem_minuscula = False
  for letra in senha:
     if letra.islower():
        tem_minuscula = True
  tem_maiuscula = False
  for letra in senha :
     if letra.isupper():
        tem_maiuscula =True
  if tamanho >= 8 and tamanho <=70 and tem_maiuscula and tem_minuscula:
      return True
  else:
     return False
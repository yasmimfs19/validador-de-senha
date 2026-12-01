def validador_senha(senha):
  tamanho = len(senha)
  if tamanho >= 8 and tamanho <=70:
      return True
  else:
     return False
from validador import validador_senha

def test_senha_true():
  assert validador_senha("SenhaForte!") is True 

def test_senha_false():
  assert validador_senha("Senha!") is False

def test_senha_sem_maiuscula():
  assert validador_senha("yasmimfraga!") is False

def test_senha_sem_minuscula():
  assert validador_senha('YASMIMFRAGA!') is False 

def test_senha_sem_especial():
  assert validador_senha('YasmimFraga') is False
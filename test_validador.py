from validador import validador_senha

def test_senha_true():
  assert validador_senha("SenhaForte!") is True 

def test_senha_false():
  assert validador_senha("Senha!") is False
from cofre import Cofre

cofre_simples = Cofre(12345)

def exibir_saldo_atual(saldo_recebido):
    if saldo_recebido is not None:
        print(f"\nSaldo: R${saldo_recebido:.2f}")
    else:
        print("\nAcesso negado: Senha incorreta.")


cofre_simples.depositar(900)
saldo_atual = cofre_simples.get_ver_saldo(1234)

exibir_saldo_atual(saldo_atual)

cofre_simples.depositar(100)
saldo_atual = cofre_simples.get_ver_saldo(12345)

exibir_saldo_atual(saldo_atual)
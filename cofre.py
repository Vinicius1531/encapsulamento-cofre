class Cofre:
    def __init__(self, senha_mestra):
        self.__senha = senha_mestra
        self.__saldo = 0.0
    
    def depositar(self, valor):
        self.__saldo += valor

    def get_ver_saldo(self, senha_digitada):
        if self.__senha == senha_digitada:
            return self.__saldo       
        else:
            return None
"""Classes dos produtos usadas no sistema da Sprint 6."""

import math
from abc import ABC, abstractmethod


class Produto(ABC):
    """Classe principal. Os tipos de produto vão herdar dela."""

    def __init__(self, codigo, nome, preco):
        """Inicializa o produto validando os atributos recebidos."""
        self.codigo = codigo
        self.nome = nome
        self.preco = preco

    @property
    def codigo(self):
        """Retorna o código do produto."""
        return self._codigo

    @codigo.setter
    def codigo(self, novo_codigo):
        """Define um código inteiro positivo."""
        if type(novo_codigo) is not int or novo_codigo <= 0:
            raise ValueError("O código precisa ser um número inteiro positivo.")
        self._codigo = novo_codigo

    @property
    def nome(self):
        """Retorna o nome do produto."""
        return self._nome

    @nome.setter
    def nome(self, novo_nome):
        """Define um nome não vazio, removendo espaços externos."""
        if not isinstance(novo_nome, str) or not novo_nome.strip():
            raise ValueError("O nome do produto não pode ficar vazio.")
        self._nome = novo_nome.strip()

    @property
    def preco(self):
        """Retorna o preço base do produto."""
        return self._preco

    @preco.setter
    def preco(self, novo_preco):
        """Define um preço finito e não negativo."""
        if (type(novo_preco) not in (int, float)
                or not math.isfinite(novo_preco) or novo_preco < 0):
            raise ValueError("O preço precisa ser um número válido e não negativo.")
        self._preco = float(novo_preco)

    @abstractmethod
    def calcular_preco_final(self):
        """Cada tipo de produto precisa ter sua própria forma de calcular."""
        pass

    def __str__(self):
        """Retorna uma descrição legível do produto."""
        return f"{self.codigo} - {self.nome} | Preço: R$ {self.preco:.2f}"

    def __repr__(self):
        """Retorna uma representação resumida para depuração."""
        return f"{type(self).__name__}(código={self.codigo}, nome={self.nome!r})"

    def __eq__(self, outro):
        """Compara produtos pelo código cadastrado."""
        # Produtos com o mesmo código são considerados o mesmo cadastro.
        if not isinstance(outro, Produto):
            return NotImplemented
        return self.codigo == outro.codigo

    def __lt__(self, outro):
        """Ordena produtos pelo preço final e, em empate, pelo código."""
        # Isso permite usar sort() para organizar pelo preço final.
        if not isinstance(outro, Produto):
            return NotImplemented
        return (self.calcular_preco_final(), self.codigo) < (
            outro.calcular_preco_final(), outro.codigo
        )


class ProdutoFisico(Produto):
    """Produto que possui peso e tem um valor de frete."""

    def __init__(self, codigo, nome, preco, peso_kg, frete_por_kg=8):
        """Inicializa o produto físico e seus dados de frete."""
        super().__init__(codigo, nome, preco)
        self.peso_kg = peso_kg
        self.frete_por_kg = frete_por_kg

    @property
    def peso_kg(self):
        """Retorna o peso do produto em quilogramas."""
        return self._peso_kg

    @peso_kg.setter
    def peso_kg(self, novo_peso):
        """Define um peso finito maior que zero."""
        if (type(novo_peso) not in (int, float)
                or not math.isfinite(novo_peso) or novo_peso <= 0):
            raise ValueError("O peso precisa ser maior que zero.")
        self._peso_kg = float(novo_peso)

    @property
    def frete_por_kg(self):
        """Retorna o custo de frete por quilograma."""
        return self._frete_por_kg

    @frete_por_kg.setter
    def frete_por_kg(self, novo_frete):
        """Define um custo de frete finito e não negativo."""
        if (type(novo_frete) not in (int, float)
                or not math.isfinite(novo_frete) or novo_frete < 0):
            raise ValueError("O valor do frete não pode ser negativo.")
        self._frete_por_kg = float(novo_frete)

    def calcular_preco_final(self):
        """Calcula o preço base acrescido do frete."""
        return round(self.preco + self.peso_kg * self.frete_por_kg, 2)

    def __str__(self):
        """Retorna o preço final formatado para o cliente."""
        return (f"{self.nome} (físico) | Preço final: "
                f"R$ {self.calcular_preco_final():.2f}")


class ProdutoDigital(Produto):
    """Produto digital que pode receber um desconto."""

    def __init__(self, codigo, nome, preco, desconto_percentual):
        """Inicializa o produto digital e valida seu desconto."""
        super().__init__(codigo, nome, preco)
        self.desconto_percentual = desconto_percentual

    @property
    def desconto_percentual(self):
        """Retorna o percentual de desconto do produto."""
        return self._desconto_percentual

    @desconto_percentual.setter
    def desconto_percentual(self, novo_desconto):
        """Define um desconto entre zero e cem por cento."""
        if (type(novo_desconto) not in (int, float)
                or not math.isfinite(novo_desconto)
                or not 0 <= novo_desconto <= 100):
            raise ValueError("O desconto deve ficar entre 0 e 100.")
        self._desconto_percentual = float(novo_desconto)

    def calcular_preco_final(self):
        """Calcula o preço base após aplicar o desconto."""
        return round(self.preco * (1 - self.desconto_percentual / 100), 2)

    def __str__(self):
        """Retorna o preço final formatado para o cliente."""
        return (f"{self.nome} (digital) | Preço final: "
                f"R$ {self.calcular_preco_final():.2f}")


class ProdutoPerecivel(Produto):
    """Produto que ganha desconto quando está próximo do vencimento."""

    def __init__(self, codigo, nome, preco, dias_para_vencer):
        """Inicializa o produto perecível e valida a validade."""
        super().__init__(codigo, nome, preco)
        self.dias_para_vencer = dias_para_vencer

    @property
    def dias_para_vencer(self):
        """Retorna quantos dias faltam para o vencimento."""
        return self._dias_para_vencer

    @dias_para_vencer.setter
    def dias_para_vencer(self, novos_dias):
        """Define um número inteiro não negativo de dias."""
        if type(novos_dias) is not int or novos_dias < 0:
            raise ValueError("Os dias para vencer devem ser um inteiro a partir de zero.")
        self._dias_para_vencer = novos_dias

    def calcular_preco_final(self):
        """Aplica desconto quando faltam até três dias para vencer."""
        if self.dias_para_vencer <= 3:
            return round(self.preco * 0.8, 2)
        return round(self.preco, 2)

    def __str__(self):
        """Retorna o preço final formatado para o cliente."""
        return (f"{self.nome} (perecível) | Preço final: "
                f"R$ {self.calcular_preco_final():.2f}")

"""Testes simples para verificar as principais regras do programa."""

import unittest

from loja import Loja
from produtos import Produto, ProdutoDigital, ProdutoFisico, ProdutoPerecivel


class TesteSistemaLoja(unittest.TestCase):
    """Confere as regras de cálculo e as validações do sistema."""

    def setUp(self):
        """Prepara produtos de cada tipo e uma loja para cada teste."""
        self.fisico = ProdutoFisico(1, "Caderno", 20, 0.5)
        self.digital = ProdutoDigital(2, "E-book", 100, 25)
        self.perecivel = ProdutoPerecivel(3, "Leite", 10, 2)
        self.loja = Loja("Minha loja")

    def test_preco_produto_fisico(self):
        """Confere o cálculo do preço de um produto físico."""
        self.assertEqual(self.fisico.calcular_preco_final(), 24)

    def test_preco_produto_digital(self):
        """Confere o cálculo do preço com desconto digital."""
        self.assertEqual(self.digital.calcular_preco_final(), 75)

    def test_preco_perecivel_com_desconto(self):
        """Confere o desconto de produto próximo do vencimento."""
        self.assertEqual(self.perecivel.calcular_preco_final(), 8)

    def test_preco_perecivel_sem_desconto(self):
        """Confere o preço de produto ainda fora da faixa de desconto."""
        produto = ProdutoPerecivel(4, "Pão", 10, 5)
        self.assertEqual(produto.calcular_preco_final(), 10)

    def test_nao_aceita_preco_negativo(self):
        """Garante que um preço negativo não altere o objeto."""
        with self.assertRaises(ValueError):
            self.fisico.preco = -1
        self.assertEqual(self.fisico.preco, 20)

    def test_nao_aceita_preco_infinito(self):
        """Rejeita preços que não sejam números finitos."""
        with self.assertRaises(ValueError):
            self.fisico.preco = float("inf")

    def test_nao_aceita_nome_vazio(self):
        """Rejeita nomes vazios ou formados apenas por espaços."""
        with self.assertRaises(ValueError):
            self.digital.nome = " "

    def test_nao_aceita_codigo_invalido(self):
        """Rejeita códigos que não sejam inteiros positivos."""
        with self.assertRaises(ValueError):
            self.digital.codigo = 0

    def test_nao_aceita_peso_invalido(self):
        """Rejeita peso igual a zero."""
        with self.assertRaises(ValueError):
            self.fisico.peso_kg = 0

    def test_nao_aceita_frete_negativo(self):
        """Rejeita custo de frete negativo."""
        with self.assertRaises(ValueError):
            self.fisico.frete_por_kg = -2

    def test_nao_aceita_desconto_maior_que_cem(self):
        """Rejeita desconto acima de cem por cento."""
        with self.assertRaises(ValueError):
            self.digital.desconto_percentual = 101

    def test_nao_aceita_dias_negativos(self):
        """Rejeita uma quantidade negativa de dias para vencer."""
        with self.assertRaises(ValueError):
            self.perecivel.dias_para_vencer = -1

    def test_nao_instancia_classe_abstrata(self):
        """Garante que Produto abstrato não seja instanciado."""
        with self.assertRaises(TypeError):
            Produto(5, "Teste", 10)

    def test_impede_codigo_repetido(self):
        """Impede cadastrar dois produtos com o mesmo código."""
        self.loja.adicionar_produto(self.fisico)
        with self.assertRaises(ValueError):
            self.loja.adicionar_produto(ProdutoDigital(1, "Outro", 10, 0))

    def test_impede_cadastrar_outro_tipo(self):
        """Impede cadastrar na loja um objeto que não seja produto."""
        with self.assertRaises(TypeError):
            self.loja.adicionar_produto("Texto qualquer")

    def test_compara_codigo_com_eq(self):
        """Compara produtos pelo código usando o método especial eq."""
        outro = ProdutoDigital(1, "Arquivo", 20, 10)
        self.assertEqual(self.fisico, outro)

    def test_ordena_com_lt(self):
        """Ordena produtos pelo preço final usando o método especial lt."""
        produtos = [self.digital, self.fisico, self.perecivel]
        produtos.sort()
        self.assertEqual([p.codigo for p in produtos], [3, 1, 2])

    def test_retorna_tupla_de_produtos(self):
        """Expõe os produtos cadastrados em uma tupla protegida."""
        self.loja.adicionar_produto(self.fisico)
        self.assertIsInstance(self.loja.produtos, tuple)

    def test_relatorio_conta_produtos(self):
        """Confere totais e média no relatório da loja."""
        self.loja.adicionar_produto(self.fisico)
        self.loja.adicionar_produto(self.digital)
        texto = self.loja.gerar_relatorio()
        self.assertIn("Total de produtos: 2", texto)
        self.assertIn("Média de preços: R$ 49.50", texto)

    def test_relatorio_loja_vazia(self):
        """Confere a mensagem do relatório quando não há produtos."""
        self.assertIn("Ainda não há produtos", self.loja.gerar_relatorio())

    def test_str_em_todas_as_classes(self):
        """Garante que cada tipo tenha uma representação legível."""
        for objeto in (self.fisico, self.digital, self.perecivel, self.loja):
            self.assertIsInstance(str(objeto), str)
            self.assertTrue(str(objeto))

    def test_validacao_nome_loja(self):
        """Rejeita nome vazio para a loja."""
        with self.assertRaises(ValueError):
            self.loja.nome = ""

    def test_repr(self):
        """Confere a representação de depuração de produto e loja."""
        self.assertIn("ProdutoFisico", repr(self.fisico))
        self.assertIn("Loja", repr(self.loja))


if __name__ == "__main__":
    unittest.main()

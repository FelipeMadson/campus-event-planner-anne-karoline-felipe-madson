import pytest

import funcoes_eventos as fe


@pytest.fixture(autouse=True)
def limpar_eventos():
    fe.eventos.clear()
    yield
    fe.eventos.clear()


def criar(id, nome="Palestra de Python"):
    return fe.criar_evento(id, nome, "20/12/2030", "Auditório", "palestra", False)


def test_criar_evento_retorna_e_armazena():
    novo = criar(1)
    assert novo == {
        "id": 1,
        "nome": "Palestra de Python",
        "data": "20/12/2030",
        "local": "Auditório",
        "categoria": "palestra",
        "participado": False,
    }
    assert fe.eventos == [novo]


def test_buscar_por_substring():
    criar(1, "Palestra de Python")
    criar(2, "Oficina de Java")
    resultados = fe.buscar_nome_evento("  PYTHON ", substring=True)
    assert [e["id"] for e in resultados] == [1]


def test_buscar_nome_exato():
    criar(1, "Palestra de Python")
    assert fe.buscar_nome_evento("palestra de python") != []
    assert fe.buscar_nome_evento("Palestra") == []


def test_buscar_sem_resultado_retorna_lista_vazia():
    assert fe.buscar_nome_evento("nada", substring=True) == []
    assert fe.buscar_nome_evento("nada") == []


def test_deletar_evento_existente():
    criar(1)
    criar(2, "Outro")
    removido = fe.deletar_evento(1)
    assert removido["id"] == 1
    assert [e["id"] for e in fe.eventos] == [2]


def test_deletar_evento_inexistente_retorna_none():
    criar(1)
    assert fe.deletar_evento(99) is None
    assert len(fe.eventos) == 1


@pytest.mark.parametrize("valor", ["20/12/2030", "01/01/2000", "29/02/2024"])
def test_validar_data_validas(valor):
    assert fe.validar_data(valor) is True


@pytest.mark.parametrize("valor", ["31/02/2025", "2025-12-20", "abc", "", None, 20122025])
def test_validar_data_invalidas(valor):
    assert fe.validar_data(valor) is False


def test_validar_data_passada():
    assert fe.validar_data("01/01/2000") is True
    assert fe.validar_data("01/01/2000", permitir_passado=False) is False
    assert fe.validar_data("01/01/2999", permitir_passado=False) is True

import sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "app"))
from services.cases import preparar_case

@pytest.mark.parametrize("resultado, esperado", [("Primeira vaga", True), ("PRIMEIRA VAGA", True), ("primeira   vaga", True), ("primeira vaga.", True), ("promocao", False), ("rimeira vaga", False), ("primeira vag", False), ("", False), ("...", False)])
def test_resultado(resultado, esperado):
    fonte = "Consegui minha primeira vaga como analista."
    citacoes = [{"texto": fonte, "id_interacao": 41}]
    case, motivo = preparar_case({"campos": {"texto": fonte}}, fonte, [resultado], citacoes, 41)
    assert (case is not None) == esperado
    if esperado:
        assert case["campos"]["texto"] == fonte
        assert case["citacoes"] == citacoes


def test_paragrafos_nao_contiguos():
    fonte = "Consegui uma vaga\n\nmas nao como analista\n\ncomo assistente. Consegui uma vaga como assistente."
    narrativa = "Consegui uma vaga\n\ncomo assistente."
    case, motivo = preparar_case({"campos": {"texto": narrativa}}, fonte, ["vaga como assistente"], [{"texto": "Consegui uma vaga", "id_interacao": 41}], 41)
    assert case is None and motivo

import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))

import simular as s  # noqa: E402


def test_saldo_do_forum():
    f = s.FORUM
    assert s.saldo(f["criados_mi"], f["eliminados_mi"]) == 89
    assert s.saldo(f["ia_criados_mi"], f["ia_eliminados_mi"]) == 1
    assert s.saldo(f["robotica_criados_mi"], f["robotica_eliminados_mi"]) == 1


def test_escritorio_100_para_11():
    assert s.escritorio_totais() == [100, 56, 26, 11]
    assert [s.reducao_pct(100, t) for t in (56, 26, 11)] == [44, 74, 89]


def test_demanda_tabela_do_pdf():
    esperado = {20: 125, 50: 100, 100: 75, 200: 50, 500: 25, 900: 15}
    for ganho, mi in esperado.items():
        assert round(s.trabalhadores_necessarios(100, 50, ganho), 6) == mi


def test_multiplicador():
    assert [s.producao_para_manter_horas(m) for m in (2, 5, 10, 20, 100)] == [100, 400, 900, 1900, 9900]


def test_humanoide_400_horas():
    r = s.humanoide(400)
    assert (r["humano_total"], r["robo_total"]) == (4800, 3500)
    assert (r["humano_hora"], r["robo_hora"], r["diferenca_pct"]) == (27.27, 8.75, 68)


def test_humanoide_100_horas_fica_mais_caro():
    r = s.humanoide(100)
    assert r["robo_hora"] == 35.0 and r["diferenca_pct"] < 0


def test_startup_490_vagas():
    t, _, a5 = s.STARTUP["5º ano"]
    assert t - a5 == 490


def test_cli_tudo_roda():
    out = subprocess.run([sys.executable, str(RAIZ / "simular.py"), "--tudo"],
                         capture_output=True, text=True, check=True).stdout
    for trecho in ("89", "11", "R$ 8,75", "490 vagas", "125 mi"):
        assert trecho in out

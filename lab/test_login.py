"""Valida no laboratório que a versão segura bloqueia a entrada que quebra a versão vulnerável."""
import app, app_seguro

ENTRADA_MALICIOSA = "' OR '1'='1"  # texto de teste clássico, rodado só no banco em memória do lab


def checa(nome, modulo):
    con = modulo.criar_banco()
    legitimo = modulo.login(con, "admin", "segredo123")
    errada = modulo.login(con, "admin", "errada")
    burla = modulo.login(con, "admin", ENTRADA_MALICIOSA)
    print(f"{nome}: login legítimo={legitimo} | senha errada={errada} | entrada maliciosa={burla}")
    return legitimo, errada, burla


v = checa("app.py (vulnerável)", app)
s = checa("app_seguro.py     ", app_seguro)
assert v == (True, False, True), "esperado: vulnerável aceita a entrada maliciosa"
assert s == (True, False, False), "esperado: seguro recusa a entrada maliciosa"
print("OK: SQL Injection presente em app.py e mitigado em app_seguro.py")

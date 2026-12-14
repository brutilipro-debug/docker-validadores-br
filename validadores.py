#!/usr/bin/env python3
"""Validadores e geradores fictícios de CPF e CNPJ para testes.

Uso:
  validadores validar-cpf 529.982.247-25
  validadores validar-cnpj 11.222.333/0001-81
  validadores validar-cnpj 12.ABC.345/01DE-35
  validadores gerar-cpf
  validadores gerar-cnpj [--alfanumerico]

Todos os números gerados são fictícios, apenas para testes e desenvolvimento.
"""
import random
import re
import sys


def _digitos_cpf(base):
    d = [int(c) for c in base]
    for pos in (9, 10):
        soma = sum(d[i] * (pos + 1 - i) for i in range(pos))
        resto = (soma * 10) % 11
        d.append(0 if resto == 10 else resto)
    return d


def cpf_valido(valor):
    numeros = re.sub(r"\D", "", valor or "")
    if len(numeros) != 11 or len(set(numeros)) == 1:
        return False
    return _digitos_cpf(numeros[:9]) == [int(c) for c in numeros]


def _valor_cnpj(c):
    return ord(c) - 48  # '0'..'9' -> 0..9, 'A'..'Z' -> 17..42


def _digitos_cnpj(base):
    valores = [_valor_cnpj(c) for c in base]
    for pesos in ([5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2],
                  [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]):
        soma = sum(v * p for v, p in zip(valores, pesos))
        resto = soma % 11
        valores.append(0 if resto < 2 else 11 - resto)
    return valores


def cnpj_valido(valor):
    limpo = re.sub(r"[^0-9A-Za-z]", "", valor or "").upper()
    if len(limpo) != 14 or len(set(limpo)) == 1:
        return False
    if not limpo[12:].isdigit():
        return False
    calculado = _digitos_cnpj(limpo[:12])
    return calculado[12:] == [int(c) for c in limpo[12:]]


def gerar_cpf(rng=random):
    while True:
        base = "".join(str(rng.randint(0, 9)) for _ in range(9))
        if len(set(base)) > 1:
            break
    d = "".join(str(x) for x in _digitos_cpf(base))
    return f"{d[:3]}.{d[3:6]}.{d[6:9]}-{d[9:]}"


def gerar_cnpj(alfanumerico=False, rng=random):
    alfabeto = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ" if alfanumerico else "0123456789"
    while True:
        base = "".join(rng.choice(alfabeto) for _ in range(12))
        if len(set(base)) > 1:
            break
    valores = _digitos_cnpj(base)
    completo = base + "".join(str(v) for v in valores[12:])
    return f"{completo[:2]}.{completo[2:5]}.{completo[5:8]}/{completo[8:12]}-{completo[12:]}"


def main(argv):
    if len(argv) < 2:
        print(__doc__.strip())
        return 2
    comando = argv[1]
    if comando in ("--help", "-h", "help"):
        print(__doc__.strip())
        return 0
    if comando == "validar-cpf" and len(argv) == 3:
        ok = cpf_valido(argv[2])
        print("válido" if ok else "inválido")
        return 0 if ok else 1
    if comando == "validar-cnpj" and len(argv) == 3:
        ok = cnpj_valido(argv[2])
        print("válido" if ok else "inválido")
        return 0 if ok else 1
    if comando == "gerar-cpf":
        print(gerar_cpf())
        return 0
    if comando == "gerar-cnpj":
        print(gerar_cnpj(alfanumerico="--alfanumerico" in argv[2:]))
        return 0
    print(__doc__.strip())
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

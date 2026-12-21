"""Mostra os últimos eventos do catálogo."""
from catalogo import listar_eventos

for quando, origem, tipo, severidade, detalhe in listar_eventos():
    print(f"{quando} | {origem:<12} | {tipo:<8} | {severidade:<7} | {detalhe}")
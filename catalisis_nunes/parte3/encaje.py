"""Calificación de encaje 1-10 (lateral para el Tigres de Nunes). Correr desde catalisis_nunes/.
Cada dato vale el % de laterales de Liga MX (600+ min) a los que supera el jugador.
  Genera 40%  pases para tiro, centros precisos    (lo que le falta a Tigres y lo que daban los laterales de Nunes)
  Llega  20%  regates, toques en el área rival
  Cuida  40%  % de duelos ganados, veces regateado (menos es mejor), intercepciones, recuperaciones"""
import pandas as pd, numpy as np
j = pd.read_csv('datos/jugadores_apertura2026.csv')
L = j[j.posicion.isin(['LB', 'LWB', 'RB', 'RWB']) & (j.minutos >= 600)]
Q = pd.read_csv('parte3/verificacion/laterales_calidad_defensa_fotmob_20261222.csv')      # duelos_pct, regateado90
V = ['pases_clave', 'centros_precisos', 'regates_exitosos', 'toques_area_rival', 'intercepciones', 'recuperaciones']
G = {'genera': ['pases_clave', 'centros_precisos'], 'llega': ['regates_exitosos', 'toques_area_rival'],
     'cuida': ['duelos_pct', 'regateado90', 'intercepciones', 'recuperaciones']}
P = {'genera': .4, 'llega': .2, 'cuida': .4}
pool = {c: (L[c] / L.minutos * 90).dropna().values for c in V}
lig = Q[Q.grupo == 'liga']
pool['duelos_pct'], pool['regateado90'] = lig.duelos_pct.values, -lig.regateado90.values
def pct(v, c):
    x = pool[c]
    return 100 * ((x < v - 1e-9).sum() + .5 * (abs(x - v) <= 1e-9).sum()) / len(x)
LOOR = dict(pases_clave=45, centros_precisos=43, regates_exitosos=12, toques_area_rival=28, intercepciones=23, recuperaciones=91)
def datos(n):
    if n == 'Layan Loor':
        d = {k: v / 1835 * 90 for k, v in LOOR.items()}
    else:
        r = j[j.jugador == n].iloc[0]
        d = {c: r[c] / r.minutos * 90 for c in V}
    q = Q[Q.jugador == n].iloc[-1]
    return d | {'duelos_pct': q.duelos_pct, 'regateado90': -q.regateado90}
N = ['Layan Loor', 'Francisco Nevárez', 'Emmanuel Echeverría', 'Anderson Duarte', 'Eder López', 'Jesús Garza', 'Mauro Laínez']
det = pd.DataFrame({n: {c: pct(v, c) for c, v in datos(n).items()} for n in N}).T
T = pd.DataFrame({g: det[cs].mean(axis=1) for g, cs in G.items()})
T['nota'] = (sum(T[g] * p for g, p in P.items()) / 10).clip(1, 10)
if __name__ == '__main__':
    print(det.round().to_string()); print(T.round(1).to_string())
    rng = np.random.default_rng(1); C = T.iloc[:5][list(G)].values; W = rng.dirichlet([1, 1, 1], 20000)
    O = (-(W @ C.T)).argsort(axis=1)
    print('primero con pesos al azar', {N[i]: round((O[:, 0] == i).mean(), 2) for i in range(5)})
    R = [w for w in W if all(.15 <= a <= .6 for a in w)]; O = (-(np.array(R) @ C.T)).argsort(axis=1)
    print('primero con pesos entre 15 y 60%', {N[i]: round((O[:, 0] == i).mean(), 2) for i in range(5)})
    vol = {'entradas': 'entradas', 'duelos': 'duelos_ganados'}
    print('8 datos del radar, mismo peso (referencia):')
    X = {}
    for n in N[:5]:
        if n == 'Layan Loor': a = {**{k: v / 1835 * 90 for k, v in LOOR.items()}, 'entradas': 22 / 1835 * 90, 'duelos_ganados': 60 / 1835 * 90}
        else:
            r = j[j.jugador == n].iloc[0]; a = {c: r[c] / r.minutos * 90 for c in V + ['entradas', 'duelos_ganados']}
        for c in ('entradas', 'duelos_ganados'): pool[c] = (L[c] / L.minutos * 90).dropna().values
        X[n] = round(np.mean([pct(v, c) for c, v in a.items()]) / 10, 1)
    print(X)

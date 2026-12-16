import json, os, time, urllib.request
import numpy as np, pandas as pd

SYMS = ['BTC', 'ETH', 'SOL', 'XRP', 'SUI', 'BNB', 'DOGE', 'ADA', 'LINK', 'AVAX', 'LTC', 'DOT', 'TRX', 'NEAR', 'ATOM', 'UNI']
IVS = os.environ.get('INTERVALS', '1d').split(',')
IVH = {'1h': 1, '4h': 4, '1d': 24}
DAYS_BY = {'1h': 730, '4h': 2190, '1d': 2190}
FEE = .0005; SLIP = .0002; MAXC = 72; COOLC = 3
HOSTS = ['https://data-api.binance.vision', 'https://api.binance.com']

def api(path):
    for h in HOSTS:
        try:
            rq = urllib.request.Request(h + path, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(rq, timeout=20) as r:
                return json.load(r)
        except Exception as e:
            print('error', h, path[:70], e)
    return None

def load(sym, iv):
    step = IVH[iv] * 3600000
    end = int(time.time() * 1000); t = end - int(os.environ.get('BT_DAYS') or DAYS_BY[iv]) * 86400000; rows = []
    while t < end:
        k = api(f'/api/v3/klines?symbol={sym}USDT&interval={iv}&startTime={t}&limit=1000')
        if not k: break
        rows += k; t = int(k[-1][0]) + step
        if len(k) < 1000: break
        time.sleep(.1)
    if not rows: return None
    df = pd.DataFrame(rows).iloc[:, :6]; df.columns = ['t', 'o', 'h', 'l', 'c', 'v']
    df = df.astype(float); df['t'] = df['t'].astype('int64')
    return df.drop_duplicates('t').set_index('t')

def indicators(df, hrs):
    c, h, l, v = df.c, df.h, df.l, df.v
    e = {n: c.ewm(span=n, adjust=False).mean() for n in (10, 20, 50, 150, 200)}
    pc = c.shift(1)
    atr = pd.concat([h - l, (h - pc).abs(), (l - pc).abs()], axis=1).max(axis=1).rolling(14).mean()
    d = c.diff(); g = d.clip(lower=0).rolling(14).sum(); ls = (-d.clip(upper=0)).rolling(14).sum()
    rsi = 100 - 100 / (1 + g / ls.replace(0, np.nan)); rsi = rsi.where(ls != 0, 100.0)
    vr = v / v.shift(1).rolling(20).mean(); vp = atr / c * 100
    tr = np.where((e[20] > e[50]) & (c > e[20]), 1, np.where((e[20] < e[50]) & (c < e[20]), -1, 0))
    sc = tr * 45 + ((rsi - 50) * 1.2).clip(-30, 30) + tr * 15 * (vr > 1.2)
    k = hrs ** .5; ok = (vp >= .2 * k) & (vp <= 5 * k) & (vr >= .7)
    s1 = np.where(ok & (sc >= 55) & (rsi < 75), 1, np.where(ok & (sc <= -55) & (rsi > 25), -1, 0))
    up = (e[10].shift(1) <= e[20].shift(1)) & (e[10] > e[20]); dn = (e[10].shift(1) >= e[20].shift(1)) & (e[10] < e[20])
    cross = np.where(up, 1, np.where(dn, -1, 0))
    bull = (e[150] > e[200]) & (c > e[200]); bear = (e[150] < e[200]) & (c < e[200])
    s2 = np.where((cross == 1) & bull, 1, np.where((cross == -1) & bear, -1, 0))
    return {'atr': atr.values, 'S1': s1, 'S2': s2, 'S3': cross, 'sc': np.abs(sc.values)}

def build(dfs, hrs):
    idx = sorted(set().union(*[set(d.index) for d in dfs.values()]))
    names = list(dfs); K = len(names); n = len(idx)
    P = {'idx': np.array(idx), 'names': names}
    for key in ('o', 'h', 'l', 'c'):
        P[key] = np.column_stack([dfs[s][key].reindex(idx).values for s in names])
    ind = {s: indicators(dfs[s].reindex(idx), hrs) for s in names}
    P['hrs'] = hrs
    P['atr'] = np.column_stack([ind[s]['atr'] for s in names])
    P['sc'] = np.column_stack([np.nan_to_num(ind[s]['sc']) for s in names])
    for k in ('S1', 'S2', 'S3'):
        P[k] = np.column_stack([np.nan_to_num(np.asarray(ind[s][k], dtype=float)) for s in names]).astype(int)
    return P

def sim(P, sig, rule, maxpos=3, risk=.01, cap=.25, feem=1.0, only=0):
    FEE = globals()['FEE'] * feem; SLIP = globals()['SLIP'] * feem
    n = len(P['idx']); O, H, L, C, A = P['o'], P['h'], P['l'], P['c'], P['atr']; SG = P[sig]
    bal = 1000.0; pos = []; cool = {}; trades = []; costs = 0.0; eq = np.zeros(n)
    stp, tpm, be = 1.5, {'A': 2.5, 'B': 1.5, 'C': 2.5, 'R': None}[rule], rule == 'C'
    def close(q, xp, i, why):
        nonlocal bal, costs
        pnl = q['side'] * (xp - q['e']) * q['q'] - FEE * 2 * q['e'] * q['q']
        bal += pnl; costs += (FEE * 2 + SLIP) * q['e'] * q['q']; trades.append(pnl); pos.remove(q)
        if why != 'señal': cool[q['s']] = i
    for i in range(1, n):
        prev = SG[i - 1]
        if rule == 'R':
            for q in list(pos):
                if prev[q['s']] == -q['side']: close(q, O[i, q['s']] * (1 - q['side'] * SLIP), i, 'señal')
        cand = np.nonzero(prev if not only else (prev == only) * prev)[0]
        if len(cand):
            mk = sum(q['side'] * (O[i, q['s']] - q['e']) * q['q'] for q in pos if not np.isnan(O[i, q['s']]))
            eqn = bal + mk
            for s in sorted(cand, key=lambda x: -P['sc'][i - 1, x]):
                if len(pos) >= maxpos or any(q['s'] == s for q in pos) or i - cool.get(s, -99) < COOLC: continue
                a = A[i - 1, s]; o = O[i, s]
                if np.isnan(a) or np.isnan(o) or a <= 0: continue
                side = int(prev[s]); e = o * (1 + side * SLIP); sd = stp * a; q = eqn * risk / sd
                if q * e > eqn * cap: q = eqn * cap / e
                pos.append({'s': s, 'side': side, 'e': e, 'q': q, 'stop': e - side * sd, 'tp': None if tpm is None else e + side * tpm * a,
                            'bel': e + side * a, 'be_on': False, 't': i})
        for q in list(pos):
            s = q['s']; hi, lo = H[i, s], L[i, s]; sd = q['side']
            if np.isnan(hi): continue
            if (lo <= q['stop']) if sd > 0 else (hi >= q['stop']):
                close(q, q['stop'] * (1 - sd * SLIP), i, 'stop'); continue
            if q['tp'] is not None and ((hi >= q['tp']) if sd > 0 else (lo <= q['tp'])):
                close(q, q['tp'], i, 'objetivo'); continue
            if be and not q['be_on'] and ((hi >= q['bel']) if sd > 0 else (lo <= q['bel'])):
                q['be_on'] = True; q['stop'] = q['e']
            if rule != 'R' and i - q['t'] >= MAXC: close(q, C[i, s], i, 'tiempo')
        eq[i] = bal + sum(q['side'] * ((C[i, q['s']] if not np.isnan(C[i, q['s']]) else q['e']) - q['e']) * q['q'] for q in pos)
    eq[0] = 1000.0
    tr = np.array(trades) if trades else np.zeros(0)
    w = tr[tr > 0]; l = tr[tr <= 0]
    dd = float((eq / np.maximum.accumulate(eq) - 1).min() * 100)
    blk = int(90 * 24 / P['hrs']); qs = [f"{(eq[min(j + blk, n) - 1] / eq[j] - 1) * 100:+.0f}%" for j in range(0, n - blk // 2, blk)]
    return {'n': len(tr), 'ret': (eq[-1] / 1000 - 1) * 100, 'dd': dd, 'ac': (len(w) / len(tr) * 100) if len(tr) else 0,
            'gm': float(w.mean()) if len(w) else 0, 'pm': float(l.mean()) if len(l) else 0, 'ex': float(tr.mean()) if len(tr) else 0,
            'costs': costs, 'tr': tr, 'q': ' '.join(qs), 'sem': len(tr) / (n * P['hrs'] / 24 / 7)}

def report(P, iv):
    names = P['names']; idx = P['idx']
    d0 = pd.to_datetime(idx[0], unit='ms').date(); d1 = pd.to_datetime(idx[-1], unit='ms').date()
    btc = P['c'][:, names.index('BTC')]; bh = (btc[~np.isnan(btc)][-1] / btc[~np.isnan(btc)][0] - 1) * 100
    rets = []
    for k in range(len(names)):
        x = P['c'][:, k]; x = x[~np.isnan(x)]
        if len(x) > 24: rets.append((x[-1] / x[0] - 1) * 100)
    nom = {'1h': '1 hora', '4h': '4 horas', '1d': '1 día'}[iv]
    out = [f'# Backtest: {d0} a {d1} (velas de {nom}, {len(names)} monedas)', '',
           f'Referencia: Bitcoin comprado y mantenido **{bh:+.1f}%**. Canasta de las {len(rets)} monedas (igual peso, sin rebalanceo) **{np.mean(rets):+.1f}%**.', '',
           'Capital 1.000 $, riesgo 1% por operación, máximo 3 posiciones, comisión 0,05% por lado y deslizamiento 0,02%. Entradas en la apertura de la vela siguiente a la señal. Parámetros fijos, sin optimizar. Cierre por tiempo a las 72 velas y espera de 3 velas tras cada cierre.', '',
           '| Señal | Salida | Oper. | Oper./sem. | Resultado | Caída máx. | Acierto | Gan. media | Pérd. media | Por oper. | Costos | Por trimestre |', '|---|---|---|---|---|---|---|---|---|---|---|---|']
    sn = {'S1': 'Actual del bot', 'S2': 'Cruce 10/20 + filtro 150/200', 'S3': 'Cruce 10/20 solo'}
    rn = {'A': 'Stop 1,5 / objetivo 2,5', 'B': 'Objetivo corto 1,5', 'C': 'Equilibrio tras +1 ATR', 'R': 'Salir con cruce contrario'}
    for sig, rules in (('S1', 'ABC'), ('S2', 'ABCR'), ('S3', 'ABCR')):
        for rl in rules:
            r = sim(P, sig, rl)
            out.append(f"| {sn[sig]} | {rn[rl]} | {r['n']} | {r['sem']:.1f} | {r['ret']:+.1f}% | {r['dd']:.1f}% | {r['ac']:.0f}% | {r['gm']:+.2f} $ | {r['pm']:+.2f} $ | {r['ex']:+.2f} $ | -{r['costs']:.0f} $ | {r['q']} |")
            print(out[-1], flush=True)
    out += ['', 'Lectura: "Por oper." positivo y estable en la mayoría de los trimestres es lo que indica una ventaja real. Un buen resultado en un solo trimestre puede ser suerte.']
    return '\n'.join(out)

def report_pos(P):
    names = P['names']; idx = P['idx']
    d0 = pd.to_datetime(idx[0], unit='ms').date(); d1 = pd.to_datetime(idx[-1], unit='ms').date()
    out = [f'# Más posiciones a la vez: {d0} a {d1} (velas de 1 día, {len(names)} monedas)', '',
           'Dos formas de repartir el riesgo: **1% c/u** (cada posición arriesga 1%, el riesgo total crece con la cantidad) y **3% total** (el riesgo total se mantiene en 3% y se reparte entre las posiciones). El tamaño de cada posición se limita para que la exposición total nunca supere 100% del capital (sin apalancamiento).', '',
           '| Señal | Salida | Máx. posiciones | Riesgo | Oper. | Oper./sem. | Resultado | Caída máx. | Acierto | Por oper. | Costos |', '|---|---|---|---|---|---|---|---|---|---|---|']
    combos = (('S1', 'A', 'Actual del bot', 'Stop 1,5 / objetivo 2,5'), ('S1', 'C', 'Actual del bot', 'Equilibrio tras +1 ATR'), ('S3', 'R', 'Cruce 10/20 solo', 'Salir con cruce contrario'))
    for sig, rl, sn, rn in combos:
        for N in (3, 6, 10, 16):
            for mode in ('1% c/u', '3% total'):
                rk = .01 if mode == '1% c/u' else .03 / N
                r = sim(P, sig, rl, maxpos=N, risk=rk, cap=min(.25, 1.0 / N))
                out.append(f"| {sn} | {rn} | {N} | {mode} | {r['n']} | {r['sem']:.1f} | {r['ret']:+.1f}% | {r['dd']:.1f}% | {r['ac']:.0f}% | {r['ex']:+.2f} $ | -{r['costs']:.0f} $ |")
                print(out[-1], flush=True)
    return '\n'.join(out)


def cut(P, a, b):
    Q = dict(P)
    for k in ('idx', 'o', 'h', 'l', 'c', 'atr', 'sc', 'S1', 'S2', 'S3'): Q[k] = P[k][a:b]
    return Q

def report_stress(P):
    names = P['names']; n = len(P['idx'])
    d0 = pd.to_datetime(P['idx'][0], unit='ms').date(); d1 = pd.to_datetime(P['idx'][-1], unit='ms').date()
    out = [f'# Prueba de estrés: {d0} a {d1} (velas de 1 día, {len(names)} monedas)', '',
           'Configuración del bot diario: señal actual del bot, 6 posiciones máximo, riesgo total 3% (0,5% c/u), sin apalancamiento. Se castiga el resultado de distintas formas para ver si la ventaja aguanta.', '',
           '| Señal / salida | Prueba | Oper. | Resultado | Caída máx. | Acierto | Por oper. |', '|---|---|---|---|---|---|---|']
    kw = dict(maxpos=6, risk=.005, cap=1 / 6)
    for rl, rn in (('A', 'Actual + Stop/objetivo (A)'), ('C', 'Actual + Equilibrio (C)')):
        def row(label, r, ret=None):
            out.append(f"| {rn} | {label} | {r['n']} | {(r['ret'] if ret is None else ret):+.1f}% | {r['dd']:.1f}% | {r['ac']:.0f}% | {r['ex']:+.2f} $ |")
            print(out[-1], flush=True)
        base = sim(P, 'S1', rl, **kw); row('Base (costos normales)', base)
        for m in (2, 3, 5): row(f'Costos x{m}', sim(P, 'S1', rl, feem=m, **kw))
        tr = np.sort(base['tr'])[::-1]
        if len(tr) > 10:
            row('Sin las 5 mejores operaciones (aprox.)', base, ret=(tr[5:].sum() / 1000) * 100)
            row('Sin las 10 mejores operaciones (aprox.)', base, ret=(tr[10:].sum() / 1000) * 100)
        row('Solo largos', sim(P, 'S1', rl, only=1, **kw))
        row('Solo cortos', sim(P, 'S1', rl, only=-1, **kw))
        h = n // 2
        row('Primera mitad del período', sim(cut(P, 0, h), 'S1', rl, **kw))
        row('Segunda mitad del período', sim(cut(P, h, n), 'S1', rl, **kw))
        row('Sin los dos primeros años del período', sim(cut(P, min(n - 100, 730), n), 'S1', rl, **kw))
    out += ['', 'Lectura: si con costos x3 sigue ganando, si sin las mejores operaciones sigue positivo y si ambas mitades dan parecido, la ventaja es más creíble. Si todo depende de una mitad, de pocas operaciones o de un solo lado (largos/cortos), es frágil.']
    return '\n'.join(out)

def main():
    parts = []
    for iv in IVS:
        dfs = {}
        for sym in SYMS:
            d = load(sym, iv)
            if d is not None and len(d) > 250: dfs[sym] = d; print(iv, sym, len(d), 'velas', flush=True)
        if 'BTC' not in dfs: print('Sin datos de BTC para', iv); continue
        P = build(dfs, IVH[iv]); parts.append(report(P, iv)); print(parts[-1])
        if iv == '1d': parts.append(report_pos(P)); parts.append(report_stress(P))
    if not parts: raise SystemExit('Sin datos de Binance')
    open('resultados.md', 'w', encoding='utf8').write('\n\n'.join(parts) + '\n')

if __name__ == '__main__':
    main()

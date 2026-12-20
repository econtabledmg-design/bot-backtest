# Backtest v4: bot "comité" sobre velas diarias.
# Cada agente mira UNA cosa y vota +1 (compra), -1 (venta) o 0 (no opina), con velas CERRADAS:
#  - Tendencia: EMA 20 / EMA 50 y precio del lado correcto de la EMA 20.
#  - Momentum: RSI 14 por encima de 55 (o debajo de 45) y precio mayor (o menor) que hace 20 días.
#  - Volumen: OBV por encima (o debajo) de su promedio de 20 días.
#  - Mercado: tendencia diaria de BTC (EMA 50 / 200).
#  - Sentimiento: índice Fear & Greed del día anterior. Con codicia extrema (>= 80) no se compra; con miedo extremo (<= 20) no se vende.
#    Las noticias (IA) no se pueden probar hacia atrás: en vivo solo frenan entradas ante un evento grave.
# Parámetros fijados de antemano, sin optimizar. Misma regla de aceptación que v3: mejorar resultado/caída en LAS DOS mitades.
import json, urllib.request
import numpy as np, pandas as pd
import backtest_v3 as V

def fear_greed():
    try:
        rq = urllib.request.Request('https://api.alternative.me/fng/?limit=0&format=json', headers={'User-Agent': 'Mozilla/5.0'})
        d = json.load(urllib.request.urlopen(rq, timeout=30))['data']
        s = pd.Series({int(x['timestamp']) * 1000: float(x['value']) for x in d}).sort_index()
        print('fear&greed', len(s), flush=True)
        return s
    except Exception as e:
        print('error fear&greed', e); return None

def votes(df):
    c, v = df.c, df.v
    e20 = c.ewm(span=20, adjust=False).mean(); e50 = c.ewm(span=50, adjust=False).mean()
    tend = np.where((e20 > e50) & (c > e20), 1, np.where((e20 < e50) & (c < e20), -1, 0))
    d = c.diff(); g = d.clip(lower=0).rolling(14).sum(); ls = (-d.clip(upper=0)).rolling(14).sum()
    rsi = (100 - 100 / (1 + g / ls.replace(0, np.nan))).where(ls != 0, 100.0)
    roc = c / c.shift(20) - 1
    mom = np.where((rsi > 55) & (roc > 0), 1, np.where((rsi < 45) & (roc < 0), -1, 0))
    obv = (np.sign(d).fillna(0) * v).cumsum(); oe = obv.rolling(20).mean()
    vol = np.where(obv > oe, 1, np.where(obv < oe, -1, 0))
    pc = c.shift(1)
    atr = pd.concat([df.h - df.l, (df.h - pc).abs(), (df.l - pc).abs()], axis=1).max(axis=1).rolling(14).mean()
    vp = atr / c * 100; vr = v / v.shift(1).rolling(20).mean(); k = 24 ** .5
    ok = (vp >= .2 * k) & (vp <= 5 * k) & (vr >= .7)
    return dict(tend=tend, mom=mom, vol=vol, rsi=rsi.values, ok=ok.values)

def committee(P, dfs, uni, need, base=False, fg=None):
    idx = P['idx']; names = P['names']; n, K = P['S1'].shape
    SG = np.zeros((n, K), dtype=int); SC = np.zeros((n, K))
    for j, s in enumerate(names):
        if s not in uni: continue
        W = votes(dfs[s].reindex(idx))
        T = np.vstack([W['tend'], W['mom'], W['vol'], P['reg']]).astype(float)
        up = (T > 0).sum(0); dn = (T < 0).sum(0)
        rsi = np.nan_to_num(W['rsi'], nan=50); ok = np.asarray(W['ok'], dtype=bool)
        buy = (up >= need) & (dn == 0) & ok & (rsi < 75)
        sell = (dn >= need) & (up == 0) & ok & (rsi > 25)
        sig = np.where(buy, 1, np.where(sell, -1, 0))
        if base:  # el comité solo confirma la señal del bot diario actual
            b = P['S1'][:, j]; sig = np.where((b != 0) & (np.where(b > 0, up, dn) >= need) & (np.where(b > 0, dn, up) == 0), b, 0)
        if fg is not None:
            sig = np.where((sig > 0) & (fg >= 80), 0, sig); sig = np.where((sig < 0) & (fg <= 20), 0, sig)
        SG[:, j] = sig; SC[:, j] = np.where(sig > 0, up, dn) * 100 + np.nan_to_num(P['sc'][:, j])
    return SG, SC

def main():
    dfs = {}
    for s in V.S16:
        d = V.load(s, '1d', 2200)
        if d is not None and len(d) > 250: dfs[s] = d; print('1d', s, len(d), flush=True)
    P = V.build(dfs, 24); n = len(P['idx'])
    F = fear_greed()
    fg = None
    if F is not None:
        fg = F.reindex(P["idx"]).ffill().shift(1).values  # valor del día anterior
        fg = np.where(np.isnan(fg), 50, fg)
    d0 = pd.to_datetime(P['idx'][0], unit='ms').date(); d1 = pd.to_datetime(P['idx'][-1], unit='ms').date()
    out = [f'# Bot comité (velas diarias): {d0} a {d1}, {len(dfs)} monedas', '',
           'Agentes: tendencia, momentum, volumen, mercado (BTC) y sentimiento (Fear & Greed). Hasta 6 posiciones, 0,5% de riesgo c/u, sin apalancamiento, costos normales. '
           'Se acepta una variante si mejora la relación resultado/caída del bot diario actual en las dos mitades del período.', '']
    U = V.S16
    VARS = [('Base (bot diario actual)', None),
            ('Comité: 3 de 4 de acuerdo, ninguno en contra', dict(need=3)),
            ('Comité: 4 de 4 de acuerdo', dict(need=4)),
            ('Bot actual + confirmación del comité (3 de 4)', dict(need=3, base=True)),
            ('Comité 3 de 4 + sentimiento (Fear & Greed)', dict(need=3, fg=True)),
            ('Bot actual + comité 3 de 4 + sentimiento', dict(need=3, base=True, fg=True)),
            ('Comité 4 de 4 + sentimiento', dict(need=4, fg=True))]
    summary = {}
    for rule, rn in (('A', 'Regla A · stop 1,5 / objetivo 2,5'), ('C', 'Regla C · equilibrio tras +1 ATR')):
        out += [f'## {rn}', ''] + V.HDR
        base = None; best = None
        for label, cfg in VARS:
            if cfg is None:
                eq, tr = V.sim(P, V.signals(P, [], U), rule)
            else:
                if cfg.get('fg') and fg is None: continue
                SG, SC = committee(P, dfs, U, cfg['need'], cfg.get('base', False), fg if cfg.get('fg') else None)
                P2 = dict(P, sc=SC); eq, tr = V.sim(P2, SG, rule)
            r = V.row(label, eq, tr, n)
            if base is None: base = r
            elif V.better(r, base):
                r['label'] += ' ✅'
                if best is None or r['full']['ratio'] > best[1]['full']['ratio']: best = (cfg, r, eq, tr)
            out.append(V.fmt(r)); print(out[-1], flush=True)
        summary[rule] = {'best': best[1]['label'] if best else None, 'cfg': best[0] if best else None}
        if best:
            cfg, r, eq, tr = best
            SG, SC = committee(P, dfs, U, cfg['need'], cfg.get('base', False), fg if cfg.get('fg') else None); P2 = dict(P, sc=SC)
            out += ['', f'Prueba de estrés de la mejor variante ({r["label"]}):', '', '| Prueba | Oper. | Resultado | Caída máx. | Por oper. |', '|---|---|---|---|---|']
            for m in (2, 3):
                e2, t2 = V.sim(P2, SG, rule, feem=m); s_ = V.stats(e2, t2)
                out.append(f"| Costos x{m} | {s_['n']} | {s_['ret']:+.1f}% | {s_['dd']:.1f}% | {s_['ex']:+.2f} $ |")
            tt = sorted([p for (_, p, _) in tr], reverse=True)
            if len(tt) > 10: out.append(f"| Sin las 10 mejores operaciones (aprox.) | {len(tt)} | {sum(tt[10:]) / 10:+.1f}% | — | — |")
            for sd, nm in ((1, 'Solo compras'), (-1, 'Solo ventas')):
                s_ = V.stats(eq, [x for x in tr if x[2] == sd]); pn = sum(x[1] for x in tr if x[2] == sd)
                out.append(f"| {nm} (aporte) | {s_['n']} | {pn / 10:+.1f}% | — | {s_['ex']:+.2f} $ |")
            for j in range(3):
                s_ = V.stats(eq, tr, j * n // 3, (j + 1) * n // 3)
                out.append(f"| Tercio {j + 1} del período | {s_['n']} | {s_['ret']:+.1f}% | {s_['dd']:.1f}% | {s_['ex']:+.2f} $ |")
        out.append('')
    out += ['Lectura: ✅ = la variante mejora resultado/caída del bot diario actual en las dos mitades. Si solo mejora una mitad, puede ser suerte y no se usa.',
            'Las noticias en vivo no entran en este backtest porque no hay titulares históricos confiables.']
    open('resultados_v4.md', 'w', encoding='utf8').write('\n'.join(out) + '\n')
    json.dump(summary, open('resumen_v4.json', 'w'), default=str, indent=1)

if __name__ == '__main__':
    main()

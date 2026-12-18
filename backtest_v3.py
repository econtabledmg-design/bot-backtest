# Backtest v3: "agentes" que mejoran la estrategia actual sin cambiar su señal base.
#  - Selector de monedas: universo más amplio (30) y se quedan las 16 más líquidas de cada día; fuerza relativa contra BTC.
#  - Contexto de mercado: tendencia diaria de BTC (EMA 50/200). En mercado alcista solo compras, en bajista solo ventas.
#  - Filtro de señales: fuerza de tendencia (ADX > 20) o precio del lado correcto de la EMA 200 de la moneda.
#  - Riesgo: baja el riesgo a la mitad si la cuenta cae 10% desde su máximo y limita a 4 las posiciones del mismo lado.
# Parámetros fijados de antemano, sin optimizar. Regla de aceptación: el agente tiene que mejorar resultado/caída en LAS DOS mitades.
import json, os, time, urllib.request
import numpy as np, pandas as pd

S16 = ['BTC', 'ETH', 'SOL', 'XRP', 'SUI', 'BNB', 'DOGE', 'ADA', 'LINK', 'AVAX', 'LTC', 'DOT', 'TRX', 'NEAR', 'ATOM', 'UNI']
S30 = S16 + ['BCH', 'ETC', 'XLM', 'FIL', 'AAVE', 'HBAR', 'ICP', 'INJ', 'APT', 'ARB', 'OP', 'ALGO', 'VET', 'SAND']
S8 = S16[:8]
FEE = .0005; SLIP = .0002; COOLC = 3
HOSTS = ['https://data-api.binance.vision', 'https://api.binance.com']
IVH = {'15m': .25, '1h': 1, '1d': 24}

def api(path):
    for h in HOSTS:
        for _ in range(3):
            try:
                rq = urllib.request.Request(h + path, headers={'User-Agent': 'Mozilla/5.0'})
                with urllib.request.urlopen(rq, timeout=20) as r:
                    return json.load(r)
            except Exception as e:
                print('error', h, path[:70], e); time.sleep(1)
    return None

def load(sym, iv, days):
    step = int(IVH[iv] * 3600000)
    end = int(time.time() * 1000); t = end - days * 86400000; rows = []
    while t < end:
        k = api(f'/api/v3/klines?symbol={sym}USDT&interval={iv}&startTime={t}&limit=1000')
        if not k: break
        rows += k; t = int(k[-1][0]) + step
        if len(k) < 1000: break
        time.sleep(.05)
    if not rows: return None
    df = pd.DataFrame(rows).iloc[:, [0, 1, 2, 3, 4, 5, 7]]; df.columns = ['t', 'o', 'h', 'l', 'c', 'v', 'qv']
    df = df.astype(float); df['t'] = df['t'].astype('int64')
    df = df.drop_duplicates('t').set_index('t')
    df = df[df.index < end - step]  # solo velas cerradas
    return df

def ind(df, hrs):
    c, h, l, v, qv = df.c, df.h, df.l, df.v, df.qv
    e = {n: c.ewm(span=n, adjust=False).mean() for n in (20, 50, 200)}
    pc = c.shift(1)
    trr = pd.concat([h - l, (h - pc).abs(), (l - pc).abs()], axis=1).max(axis=1)
    atr = trr.rolling(14).mean()
    d = c.diff(); g = d.clip(lower=0).rolling(14).sum(); ls = (-d.clip(upper=0)).rolling(14).sum()
    rsi = 100 - 100 / (1 + g / ls.replace(0, np.nan)); rsi = rsi.where(ls != 0, 100.0)
    vr = v / v.shift(1).rolling(20).mean(); vp = atr / c * 100
    tr = np.where((e[20] > e[50]) & (c > e[20]), 1, np.where((e[20] < e[50]) & (c < e[20]), -1, 0))
    sc = tr * 45 + ((rsi - 50) * 1.2).clip(-30, 30) + tr * 15 * (vr > 1.2)
    k = hrs ** .5; ok = (vp >= .2 * k) & (vp <= 5 * k) & (vr >= .7)
    s1 = np.where(ok & (sc >= 55) & (rsi < 75), 1, np.where(ok & (sc <= -55) & (rsi > 25), -1, 0))
    # ADX de Wilder
    up = h.diff(); dn = -l.diff()
    pdm = pd.Series(np.where((up > dn) & (up > 0), up, 0.0), index=c.index); mdm = pd.Series(np.where((dn > up) & (dn > 0), dn, 0.0), index=c.index)
    atw = trr.ewm(alpha=1 / 14, adjust=False).mean()
    pdi = 100 * pdm.ewm(alpha=1 / 14, adjust=False).mean() / atw; mdi = 100 * mdm.ewm(alpha=1 / 14, adjust=False).mean() / atw
    dx = 100 * (pdi - mdi).abs() / (pdi + mdi).replace(0, np.nan)
    adx = dx.ewm(alpha=1 / 14, adjust=False).mean()
    bars_day = max(1, int(round(24 / hrs)))
    liq = qv.rolling(30 * bars_day, min_periods=10 * bars_day).mean()
    mom = c / c.shift(60 * bars_day) - 1
    side200 = np.sign(c - e[200]).where(c.notna(), 0)
    return dict(atr=atr, S1=s1, sc=np.abs(sc), adx=adx, liq=liq, mom=mom, s200=side200)

def build(dfs, hrs):
    idx = sorted(set().union(*[set(d.index) for d in dfs.values()]))
    names = list(dfs)
    P = {'idx': np.array(idx), 'names': names, 'hrs': hrs}
    for key in ('o', 'h', 'l', 'c'):
        P[key] = np.column_stack([dfs[s][key].reindex(idx).values for s in names])
    I = {s: ind(dfs[s].reindex(idx), hrs) for s in names}
    for key in ('atr', 'sc', 'adx', 'liq', 'mom', 's200'):
        P[key] = np.column_stack([np.asarray(I[s][key], dtype=float) for s in names])
    P['S1'] = np.column_stack([np.nan_to_num(np.asarray(I[s]['S1'], dtype=float)) for s in names]).astype(int)
    # Contexto: tendencia diaria de BTC (con datos hasta la vela de la señal)
    b = dfs['BTC'].reindex(idx).c.ffill()
    if hrs < 24:
        bd = b.groupby((pd.to_datetime(b.index, unit='ms')).floor('D').values).last()
        e50 = bd.ewm(span=50, adjust=False).mean(); e200 = bd.ewm(span=200, adjust=False).mean()
        reg_d = pd.Series(np.where((bd > e200) & (e50 > e200), 1, np.where((bd < e200) & (e50 < e200), -1, 0)), index=bd.index).shift(1)  # día anterior cerrado
        days = pd.to_datetime(b.index, unit='ms').floor('D')
        reg = reg_d.reindex(days).fillna(0).values
    else:
        e50 = b.ewm(span=50, adjust=False).mean(); e200 = b.ewm(span=200, adjust=False).mean()
        reg = np.where((b > e200) & (e50 > e200), 1, np.where((b < e200) & (e50 < e200), -1, 0))
    P['reg'] = np.asarray(reg, dtype=float)
    P['btcmom'] = P['mom'][:, names.index('BTC')]
    return P

def signals(P, ag, uni=None):
    """Aplica los agentes de selección, contexto y señales sobre la señal base. Todo con datos hasta la vela de la señal."""
    SG = P['S1'].copy(); n, K = SG.shape
    if uni is not None:
        SG[:, [j for j, s in enumerate(P['names']) if s not in uni]] = 0
    if 'liq' in ag:  # selector: solo las 16 más líquidas de ese día
        L = np.nan_to_num(P['liq'], nan=-1)
        rank = (-L).argsort(axis=1).argsort(axis=1)
        SG[(rank >= 16) | (L <= 0)] = 0
    if 'rs' in ag:  # selector: fuerza relativa contra BTC (compras solo si la moneda le gana a BTC en 60 días, ventas si pierde)
        rs = P['mom'] - P['btcmom'][:, None]
        rs[:, P['names'].index('BTC')] = np.where(np.isnan(P['btcmom']), np.nan, P['btcmom'])
        bad = np.isnan(rs) | ((SG > 0) & (rs <= 0)) | ((SG < 0) & (rs >= 0))
        SG[bad] = 0
    if 'ctx' in ag:  # contexto: tendencia de BTC
        r = P['reg'][:, None]
        SG[((r > 0) & (SG < 0)) | ((r < 0) & (SG > 0))] = 0
    if 'adx' in ag:
        SG[~(np.nan_to_num(P['adx']) > 20)] = 0
    if 'e200' in ag:
        SG[np.nan_to_num(P['s200']) * SG <= 0] = 0
    return SG

def sim(P, SG, rule, maxpos=6, risk=.005, cap=1 / 6, feem=1.0, ddcut=False, sidecap=None, maxc=72):
    fee = FEE * feem; slip = SLIP * feem
    n = len(P['idx']); O, H, L, C, A = P['o'], P['h'], P['l'], P['c'], P['atr']
    bal = 1000.0; peak = 1000.0; pos = []; cool = {}; trades = []; eq = np.zeros(n); eq[0] = 1000.0
    stp, tpm, be = 1.5, 2.5, rule == 'C'
    def close(q, xp, i):
        nonlocal bal
        pnl = q['side'] * (xp - q['e']) * q['q'] - fee * 2 * q['e'] * q['q']
        bal += pnl; trades.append((i, pnl, q['side'])); pos.remove(q); cool[q['s']] = i
    for i in range(1, n):
        prev = SG[i - 1]
        cand = np.nonzero(prev)[0]
        if len(cand):
            mk = sum(q['side'] * (O[i, q['s']] - q['e']) * q['q'] for q in pos if not np.isnan(O[i, q['s']]))
            eqn = bal + mk
            rk = risk * (.5 if ddcut and eq[i - 1] < .9 * peak else 1)
            for s in sorted(cand, key=lambda x: -np.nan_to_num(P['sc'][i - 1, x])):
                if len(pos) >= maxpos or any(q['s'] == s for q in pos) or i - cool.get(s, -99) < COOLC: continue
                side = int(prev[s])
                if sidecap and sum(1 for q in pos if q['side'] == side) >= sidecap: continue
                a = A[i - 1, s]; o = O[i, s]
                if np.isnan(a) or np.isnan(o) or a <= 0: continue
                e = o * (1 + side * slip); sd = stp * a; q = eqn * rk / sd
                if q * e > eqn * cap: q = eqn * cap / e
                pos.append({'s': s, 'side': side, 'e': e, 'q': q, 'stop': e - side * sd, 'tp': e + side * tpm * a, 'bel': e + side * a, 'be_on': False, 't': i})
        for q in list(pos):
            s = q['s']; hi, lo = H[i, s], L[i, s]; sd = q['side']
            if np.isnan(hi): continue
            if (lo <= q['stop']) if sd > 0 else (hi >= q['stop']):
                close(q, q['stop'] * (1 - sd * slip), i); continue
            if (hi >= q['tp']) if sd > 0 else (lo <= q['tp']):
                close(q, q['tp'], i); continue
            if be and not q['be_on'] and ((hi >= q['bel']) if sd > 0 else (lo <= q['bel'])):
                q['be_on'] = True; q['stop'] = q['e']
            if i - q['t'] >= maxc: close(q, C[i, s], i)
        eq[i] = bal + sum(q['side'] * ((C[i, q['s']] if not np.isnan(C[i, q['s']]) else q['e']) - q['e']) * q['q'] for q in pos)
        peak = max(peak, eq[i])
    return eq, trades

def stats(eq, trades, a=0, b=None):
    b = len(eq) if b is None else b
    e = eq[a:b]; e = e / e[0] * 1000
    t = np.array([p for (i, p, s) in trades if a <= i < b]) if trades else np.zeros(0)
    dd = float((e / np.maximum.accumulate(e) - 1).min() * 100)
    ret = (e[-1] / 1000 - 1) * 100
    return {'n': len(t), 'ret': ret, 'dd': dd, 'ac': float((t > 0).mean() * 100) if len(t) else 0.0,
            'ex': float(t.mean()) if len(t) else 0.0, 'ratio': ret / max(1.0, -dd)}

AGENTS = [
    ('Base (bot diario actual)', [], {}),
    ('+ Selector: 16 más líquidas de 30', ['liq'], {'u': 30}),
    ('+ Selector: fuerza relativa vs BTC', ['rs'], {}),
    ('+ Contexto: tendencia de BTC', ['ctx'], {}),
    ('+ Señales: ADX > 20', ['adx'], {}),
    ('+ Señales: lado de la EMA 200', ['e200'], {}),
    ('+ Riesgo: mitad tras -10% y máx. 4 del mismo lado', [], {'risk': True}),
]

def run_variant(P, ag, opt, rule, uni_default, feem=1.0, **kw):
    uni = S30 if opt.get('u') == 30 else uni_default
    SG = signals(P, ag, uni)
    extra = dict(ddcut=True, sidecap=4) if opt.get('risk') else {}
    extra.update(kw)
    return sim(P, SG, rule, feem=feem, **extra)

def row(label, eq, tr, n):
    h = n // 2
    f, a, b = stats(eq, tr), stats(eq, tr, 0, h), stats(eq, tr, h, n)
    return {'label': label, 'full': f, 'h1': a, 'h2': b}

def fmt(r):
    f, a, b = r['full'], r['h1'], r['h2']
    return f"| {r['label']} | {f['n']} | {f['ret']:+.1f}% | {f['dd']:.1f}% | {f['ac']:.0f}% | {f['ex']:+.2f} $ | {a['ret']:+.1f}% / {a['dd']:.0f}% | {b['ret']:+.1f}% / {b['dd']:.0f}% |"

HDR = ['| Variante | Oper. | Resultado | Caída máx. | Acierto | Por oper. | 1ª mitad (res. / caída) | 2ª mitad (res. / caída) |', '|---|---|---|---|---|---|---|---|']

def better(r, base):
    return r['full']['n'] >= .3 * base['full']['n'] and r['h1']['ratio'] > base['h1']['ratio'] and r['h2']['ratio'] > base['h2']['ratio']

def daily(out, summary):
    dfs = {}
    for s in S30:
        d = load(s, '1d', 2200)
        if d is not None and len(d) > 250: dfs[s] = d; print('1d', s, len(d), flush=True)
    P = build(dfs, 24); n = len(P['idx'])
    d0 = pd.to_datetime(P['idx'][0], unit='ms').date(); d1 = pd.to_datetime(P['idx'][-1], unit='ms').date()
    out += [f'# Agentes sobre el bot diario: {d0} a {d1}', '',
            'Configuración del bot diario actual: señal actual, hasta 6 posiciones, 0,5% de riesgo c/u, sin apalancamiento, costos normales. Cada agente se prueba solo, sobre la misma base. Se acepta si mejora la relación resultado/caída en las dos mitades del período.', '']
    for rule, rn in (('A', 'Regla A · stop 1,5 / objetivo 2,5'), ('C', 'Regla C · equilibrio tras +1 ATR')):
        out += [f'## {rn}', ''] + HDR
        base = None; acc = []
        for label, ag, opt in AGENTS:
            eq, tr = run_variant(P, ag, opt, rule, S16)
            r = row(label, eq, tr, n)
            if base is None: base = r
            elif better(r, base): acc.append((label, ag, opt)); r['label'] += ' ✅'
            out.append(fmt(r)); print(out[-1], flush=True)
        summary[f'1d_{rule}_acc'] = [a[0] for a in acc]
        # combinación de los aceptados
        ag = sorted({x for a in acc for x in a[1]}); opt = {}
        for a in acc: opt.update(a[2])
        if acc:
            eq, tr = run_variant(P, ag, opt, rule, S16)
            r = row('**Combinación de los aceptados**', eq, tr, n); out.append(fmt(r)); print(out[-1], flush=True)
            summary[f'1d_{rule}_comb'] = {'ag': ag, 'opt': opt, **r}
            out += ['', f'Prueba de estrés de la combinación ({rn}):', '', '| Prueba | Oper. | Resultado | Caída máx. | Por oper. |', '|---|---|---|---|---|']
            for m in (2, 3):
                e2, t2 = run_variant(P, ag, opt, rule, S16, feem=m); s_ = stats(e2, t2)
                out.append(f"| Costos x{m} | {s_['n']} | {s_['ret']:+.1f}% | {s_['dd']:.1f}% | {s_['ex']:+.2f} $ |")
            tt = sorted([p for (_, p, _) in tr], reverse=True)
            if len(tt) > 10: out.append(f"| Sin las 10 mejores operaciones (aprox.) | {len(tt)} | {sum(tt[10:]) / 10:+.1f}% | — | — |")
            for sd, nm in ((1, 'Solo compras'), (-1, 'Solo ventas')):
                s_ = stats(eq, [x for x in tr if x[2] == sd]); pn = sum(x[1] for x in tr if x[2] == sd)
                out.append(f"| {nm} (aporte) | {s_['n']} | {pn / 10:+.1f}% | — | {s_['ex']:+.2f} $ |")
            # tercios
            for j in range(3):
                s_ = stats(eq, tr, j * n // 3, (j + 1) * n // 3)
                out.append(f"| Tercio {j + 1} del período | {s_['n']} | {s_['ret']:+.1f}% | {s_['dd']:.1f}% | {s_['ex']:+.2f} $ |")
        out.append('')

def intraday(out, summary, iv, days, uni):
    dfs = {}
    for s in uni:
        d = load(s, iv, days)
        if d is not None and len(d) > 500: dfs[s] = d; print(iv, s, len(d), flush=True)
    if 'BTC' not in dfs: out.append(f'Sin datos para {iv}'); return
    P = build(dfs, IVH[iv]); n = len(P['idx'])
    d0 = pd.to_datetime(P['idx'][0], unit='ms').date(); d1 = pd.to_datetime(P['idx'][-1], unit='ms').date()
    nom = {'15m': '15 minutos', '1h': '1 hora'}[iv]
    kw = dict(maxpos=3, risk=.01, cap=.25, maxc=int(24 / IVH[iv]) if iv == '15m' else 72)
    out += [f'# Agentes sobre el bot de {nom}: {d0} a {d1} ({len(dfs)} monedas)', '',
            'Configuración del bot actual de esa temporalidad: hasta 3 posiciones, 1% de riesgo c/u, costos normales. El contexto usa la tendencia DIARIA de BTC del día anterior.', '']
    for rule in ('A', 'C'):
        out += [f'## Regla {rule}', ''] + HDR
        base = None; acc = []
        for label, ag, opt in [('Base (bot actual)', [], {}), ('+ Contexto: tendencia de BTC', ['ctx'], {}), ('+ Señales: ADX > 20', ['adx'], {}),
                               ('+ Señales: lado de la EMA 200', ['e200'], {}), ('+ Selector: fuerza relativa vs BTC', ['rs'], {}),
                               ('+ Riesgo: mitad tras -10% y máx. 2 del mismo lado', [], {'risk': True}),
                               ('Todos juntos', ['ctx', 'adx', 'e200', 'rs'], {'risk': True})]:
            SG = signals(P, ag, list(dfs))
            ex = dict(ddcut=True, sidecap=2) if opt.get('risk') else {}
            eq, tr = sim(P, SG, rule, **kw, **ex)
            r = row(label, eq, tr, n)
            if base is None: base = r
            elif better(r, base): acc.append(label); r['label'] += ' ✅'
            out.append(fmt(r)); print(out[-1], flush=True)
        summary[f'{iv}_{rule}'] = acc
        out.append('')

def main():
    out = []; summary = {}
    if 'd' in os.environ.get('PARTS', 'd,h,q'): daily(out, summary)
    if 'h' in os.environ.get('PARTS', 'd,h,q'): intraday(out, summary, '1h', 730, S16)
    if 'q' in os.environ.get('PARTS', 'd,h,q'): intraday(out, summary, '15m', 365, S8)
    out += ['', 'Lectura: ✅ = el agente mejora resultado/caída en las dos mitades. Si un agente solo mejora una mitad, puede ser suerte y no se usa.']
    open('resultados_v3.md', 'w', encoding='utf8').write('\n'.join(out) + '\n')
    json.dump(summary, open('resumen_v3.json', 'w'), default=str, indent=1)

if __name__ == '__main__':
    main()

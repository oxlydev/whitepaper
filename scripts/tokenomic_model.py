# Tokenomic model of the whitepaper (chapters 9, 10, 12, 13 and appendix G): prints the table values and writes the
# matching figures (SVG, id + en) into <lang>/.gitbook/assets.   python3 scripts/tokenomic_model.py .
import sys, json, math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

WP = sys.argv[1] if len(sys.argv) > 1 else "."
INK, GRID, MUTED = "#1a1d22", "#e6e9ee", "#8f99a8"
BLUE, PURPLE, MAGENTA, CYAN, AMBER, RED, LIGHT = "#2f6bff", "#7b3cff", "#d23cf0", "#16b6e6", "#f2a900", "#e5484d", "#b7c3d6"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 8, "text.color": INK, "axes.labelcolor": INK,
    "axes.edgecolor": INK, "xtick.color": INK, "ytick.color": INK, "axes.linewidth": 0.8,
    "svg.fonttype": "path", "svg.hashsalt": "oxly",
})

def num(x, lang, d=1):
    s = f"{x:,.{d}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".") if lang == "id" else s
def mil(x, lang, d=1):   # millions
    return f"{num(x / 1e6, lang, d)} {'jt' if lang == 'id' else 'M'}"
def usd(x, lang, d=2):
    return "$" + num(x, lang, d)

def style(ax, ygrid=True):
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    if ygrid: ax.yaxis.grid(True, color=GRID, lw=0.8); ax.set_axisbelow(True)

def save(fig, lang, n):
    fig.savefig(f"{WP}/{lang}/.gitbook/assets/{lang}-figure-{n:02d}.svg", bbox_inches="tight", pad_inches=0.04,
                metadata={"Date": None}, facecolor="white")
    plt.close(fig)

M = 1e6
SUPPLY = 100 * M
ALLOC = [  # key, id, en, pct, color
    ("airdrop", "Airdrop Program", "Airdrop Program", 37, BLUE),
    ("staking", "Staking Reward", "Staking Reward", 20, PURPLE),
    ("gas", "Gas Subsidy", "Gas Subsidy", 15, CYAN),
    ("core", "Core Contributors", "Core Contributors", 12, MAGENTA),
    ("ops", "Operational Cost", "Operational Cost", 10, AMBER),
    ("foundation", "Foundation", "Foundation", 6, MUTED),
]
TIERS = [1_500, 7_500, 35_000, 150_000, 1_500_000]
FEE = 50_000  # listing and launchpad fee, OXLY

# ── scheduled release ────────────────────────────────────────────────────────
def core(m):  return 750_000 if 12 <= m <= 57 and (m - 12) % 3 == 0 else 0
def found(m): return 125_000 if 7 <= m <= 54 else 0
def ops(m):   return 10 * M / 60 if 1 <= m <= 60 else 0

def year_emission():
    rows = []
    for y in range(1, 6):
        ms = range(12 * (y - 1) + 1, 12 * y + 1)
        rows.append(dict(year=y, airdrop=8 * M if y == 1 else 0, core=sum(core(m) for m in ms),
                         foundation=sum(found(m) for m in ms), ops=sum(ops(m) for m in ms)))
    return rows

# ── 24-month scenarios ───────────────────────────────────────────────────────
SCEN = {
    "Low":  dict(vol=(0.05e6, 0.5e6), buyers=(50, 500, 100),   gas=(300, 50, 10, 2, 0),    stake=0.15, listing=2,  launch=1, claimed=0.70, sold=0.60, disc=0.10, subsidy=50_000),
    "Base": dict(vol=(0.2e6, 3e6),    buyers=(200, 3000, 200), gas=(1000, 200, 40, 10, 1), stake=0.25, listing=5,  launch=2, claimed=0.80, sold=0.45, disc=0.15, subsidy=150_000),
    "High": dict(vol=(0.5e6, 10e6),   buyers=(500, 10000, 300), gas=(2000, 400, 60, 15, 2), stake=0.30, listing=15, launch=5, claimed=0.90, sold=0.30, disc=0.20, subsidy=300_000),
}
# Airdrop: session 1 starts at TGE and can be claimed while it runs; the model front-loads the claims (months 1–3,
# 50/30/20%) to stay conservative. Sessions 2 and 3 are not scheduled yet: months 7–9 and 13–15 at maximum quota are
# assumptions.
CLAIM = {1: 8 * M * .5, 2: 8 * M * .3, 3: 8 * M * .2,
         7: 12 * M * .5, 8: 12 * M * .3, 9: 12 * M * .2,
         13: 17 * M * .5, 14: 17 * M * .3, 15: 17 * M * .2}
P0, EPS = 0.025, 0.5

def ramp(a, b, m, n=24): return a + (b - a) * (m - 1) / (n - 1)

def simulate(name):
    s = SCEN[name]; gas24 = sum(c * t for c, t in zip(s["gas"], TIERS))
    released = staked = gas_locked = used = burned_usd = 0.0
    P = P0; out = []
    for m in range(1, 25):
        air = CLAIM.get(m, 0) * s["claimed"]
        reward = min(0.24 * staked, 4 * M) / 12
        rel = air + ops(m) + found(m) + core(m) + reward + s["subsidy"]
        released += rel
        new_gas = gas24 * m / 24 - gas_locked; gas_locked += new_gas
        target_stake = s["stake"] * released
        new_stake = max(0.0, target_stake - staked); staked = max(staked, target_stake)
        fee_oxly = (s["listing"] + s["launch"]) * FEE * min(1, m / 6)   # listings ramp up over the first half year
        used += fee_oxly / 2   # the burned half; the operational half goes back to the market (counted in S)
        float_ = max(released - staked - gas_locked - used, 0.02 * released)
        vol = ramp(*s["vol"], m); bb_usd = vol * 30 * 0.002 * 0.8 * (1 - s["disc"]); burned_usd += bb_usd
        buyers = ramp(s["buyers"][0], s["buyers"][1], m) * s["buyers"][2]
        D = bb_usd / P + buyers / P + fee_oxly + new_stake + new_gas
        S = air * s["sold"] + ops(m) + s["subsidy"] + 0.3 * core(m) + 0.5 * found(m) + 0.3 * reward + 0.5 * fee_oxly   # ops half of fees is sold
        chg = max(-0.4, min(0.6, EPS * (D - S) / float_))
        out.append(dict(m=m, P=P, released=released, staked=staked + gas_locked, used=used, float=float_,
                        circ=released, vol=vol, bb=burned_usd, mcap=P * released, mult=EPS * released / float_))
        P *= 1 + chg
    return out

SIM = {n: simulate(n) for n in SCEN}

# ── print tables ─────────────────────────────────────────────────────────────
def table():
    r = {}
    r["emission"] = year_emission()
    m6 = dict(airdrop=8 * M, ops=sum(ops(m) for m in range(1, 7)), core=sum(core(m) for m in range(1, 7)),
              foundation=sum(found(m) for m in range(1, 7)))
    r["m6"] = m6
    g = SCEN["Base"]["gas"]
    r["util6"] = dict(gas=sum(c * t for c, t in zip(g, TIERS)), stake=1 * M, listing=30 * FEE, launch=10 * FEE)
    r["sim"] = {n: [x for x in SIM[n] if x["m"] in (6, 12, 24)] for n in SIM}
    r["minP"] = {n: min(x["P"] for x in SIM[n]) for n in SIM}
    return r
R = table()
print(json.dumps(R, indent=1, default=lambda o: round(o, 4)))

# ── figures ──────────────────────────────────────────────────────────────────
for lang in ("id", "en"):
    T = (lambda i, e: i) if lang == "id" else (lambda i, e: e)

    # 07 allocation donut
    fig, ax = plt.subplots(figsize=(5.8, 2.35))
    ax.pie([a[3] for a in ALLOC], colors=[a[4] for a in ALLOC], startangle=90, counterclock=False,
           wedgeprops=dict(width=0.38, edgecolor="white", linewidth=1.5),
           )
    ax.text(0, 0.08, T("100 juta", "100 million"), ha="center", fontsize=9, fontweight="bold")
    ax.text(0, -0.16, "OXLY", ha="center", fontsize=8, color=MUTED)
    ax.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=a[4]) for a in ALLOC],
              labels=[f"{a[1] if lang == 'id' else a[2]} · {a[3]}% · {a[3]} {T('jt', 'M')}" for a in ALLOC],
              loc="center left", bbox_to_anchor=(1.0, 0.5), frameon=False, fontsize=8, handlelength=1, handleheight=1)
    ax.set_title(T("Komunitas 72% · Tim 28%", "Community 72% · Team 28%"), fontsize=8.5, color=INK, loc="left", x=1.02, y=0.93)
    save(fig, lang, 7)

    # 08 scheduled emission per year
    E = R["emission"]; fig, ax = plt.subplots(figsize=(6.9, 3.0)); style(ax)
    xs = [e["year"] for e in E]; bottom = [0] * 5
    for key, lab_id, lab_en, col in (("airdrop", "Airdrop Program (sesi 1)", "Airdrop Program (session 1)", BLUE),
                                     ("core", "Core Contributors", "Core Contributors", MAGENTA),
                                     ("foundation", "Foundation", "Foundation", MUTED),
                                     ("ops", "Operational Cost", "Operational Cost", AMBER)):
        v = [e[key] / M for e in E]
        ax.bar(xs, v, bottom=bottom, color=col, width=0.62, label=T(lab_id, lab_en), edgecolor="white", linewidth=0.6)
        bottom = [b + x for b, x in zip(bottom, v)]
    for x, b in zip(xs, bottom): ax.text(x, b + 0.25, num(b, lang), ha="center", fontsize=8)
    ax.set_xticks(xs); ax.set_xlabel(T("Tahun setelah TGE", "Years after TGE")); ax.set_ylabel(T("Juta OXLY", "Million OXLY"))
    ax.set_ylim(0, 13.5); ax.legend(frameon=False, fontsize=7.5, loc="upper right")
    save(fig, lang, 8)

    # 09 APY curve
    fig, ax = plt.subplots(figsize=(6.1, 2.2)); style(ax)
    xs = [i / 10 for i in range(1, 501)]
    ax.plot(xs, [min(24, 4 / x * 100) for x in xs], color=BLUE, lw=2)
    ax.axvline(4 / 0.24, color="#9aa3b0", lw=0.9, ls="--")
    ax.text(4 / 0.24 + 0.6, 21.5, T("Titik jenuh: 16,7 jt OXLY", "Saturation: 16.7M OXLY"), fontsize=7.5, color="#5d6876")
    ax.text(1, 25.2, T("APY tetap 24%", "APY stays 24%"), fontsize=7.5, color=BLUE)
    for x in (25, 40):
        ax.plot(x, 4 / x * 100, "o", color=BLUE, ms=4)
        ax.text(x + 0.6, 4 / x * 100 + 1.2, f"{x} {T('jt', 'M')} → APY {num(4 / x * 100, lang, 0)}%", fontsize=7.5)
    ax.set_xlim(0, 50); ax.set_ylim(0, 28)
    ax.set_xlabel(T("Total OXLY yang di-stake (juta)", "Total OXLY staked (million)")); ax.set_ylabel("APY (%)")
    save(fig, lang, 9)

    # 12 utility demand vs scheduled supply, months 0–6
    u = R["util6"]; sup = sum(R["m6"].values()); dem = sum(u.values())
    fig, ax = plt.subplots(figsize=(7.2, 2.15)); style(ax, ygrid=False); ax.xaxis.grid(True, color=GRID); ax.set_axisbelow(True)
    left = 0
    for key, li, le, col in (("gas", "Oxly Gas Staking", "Oxly Gas Staking", BLUE), ("stake", "Oxly Staking", "Oxly Staking", PURPLE),
                             ("listing", "Listing", "Listing", MAGENTA), ("launch", "Launchpad", "Launchpad", CYAN)):
        ax.barh(1, u[key] / M, left=left, color=col, height=0.55, label=T(li, le), edgecolor="white"); left += u[key] / M
    ax.barh(0, sup / M, color=MUTED, height=0.55, label=T("Supply terjadwal", "Scheduled supply"))
    ax.text(dem / M + 0.15, 1, mil(dem, lang), va="center", fontsize=8); ax.text(sup / M + 0.15, 0, mil(sup, lang), va="center", fontsize=8)
    ax.set_yticks([1, 0]); ax.set_yticklabels([T("Kebutuhan utilitas\n(skenario contoh)", "Utility demand\n(example scenario)"),
                                               T("Supply terjadwal maks.\n(bulan 0–6)", "Max scheduled supply\n(months 0–6)")])
    ax.set_xlabel(T("Juta OXLY", "Million OXLY")); ax.set_xlim(0, max(dem, sup) / M * 1.18)
    ax.legend(frameon=False, fontsize=7, ncol=5, loc="upper center", bbox_to_anchor=(0.5, -0.32))
    save(fig, lang, 12)

    # 14 where released OXLY goes (Base)
    b = SIM["Base"]; ms = [x["m"] for x in b]
    st = [x["staked"] / M for x in b]; us = [x["used"] / M for x in b]; fl = [(x["released"] - x["staked"] - x["used"]) / M for x in b]
    fig, ax = plt.subplots(figsize=(6.7, 2.8)); style(ax)
    ax.stackplot(ms, st, us, fl, colors=[PURPLE, RED, CYAN], alpha=0.9,
                 labels=[T("Tertahan di Oxly Staking & Gas Staking", "Held in Oxly Staking & Gas Staking"),
                         T("Di-burn dari listing & launchpad", "Burned from listing & launchpad"), T("Free float (sebelum buyback)", "Free float (before buyback)")])
    ax.plot(ms, [x["released"] / M for x in b], color=AMBER, lw=1.6, label=T("Total OXLY dirilis", "Total OXLY released"))
    ax.text(24.3, b[-1]["released"] / M, mil(b[-1]["released"], lang) + T(" total", " total"), va="center", fontsize=7.5)
    ax.set_xlim(1, 24); ax.set_xlabel(T("Bulan setelah TGE", "Months after TGE")); ax.set_ylabel(T("Juta OXLY", "Million OXLY"))
    ax.legend(frameon=False, fontsize=7, loc="upper left")
    save(fig, lang, 14)

    # 15 free float share per scenario
    fig, ax = plt.subplots(figsize=(6.7, 2.6)); style(ax)
    for n, col, li, le in (("Low", MUTED, "Low (adopsi rendah)", "Low (low adoption)"), ("Base", BLUE, "Base (adopsi moderat)", "Base (moderate adoption)"),
                           ("High", PURPLE, "High (adopsi tinggi)", "High (high adoption)")):
        y = [(x["released"] - x["staked"] - x["used"]) / x["released"] * 100 for x in SIM[n]]
        ax.plot(ms, y, color=col, lw=1.8, label=T(li, le)); ax.text(24.3, y[-1], f"{n} {num(y[-1], lang, 0)}%", va="center", fontsize=7.5, color=col)
    ax.set_ylim(0, 100); ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.0f}%"))
    ax.set_xlim(1, 24); ax.set_xlabel(T("Bulan setelah TGE", "Months after TGE")); ax.set_ylabel(T("Free float\n(% dari OXLY dirilis)", "Free float\n(% of released OXLY)"))
    ax.legend(frameon=False, fontsize=7, loc="lower left")
    save(fig, lang, 15)

    # 16 cumulative buyback USD
    fig, ax = plt.subplots(figsize=(6.7, 2.6)); style(ax)
    for n, col, lab in (("Low", MUTED, "($0,05 → $0,5 jt/hari)"), ("Base", BLUE, "($0,2 → $3 jt/hari)"), ("High", PURPLE, "($0,5 → $10 jt/hari)")):
        lab = lab if lang == "id" else lab.replace(",", ".").replace(" jt/hari", "M/day")
        y = [x["bb"] / M for x in SIM[n]]
        ax.plot(ms, y, color=col, lw=1.8, label=f"{n} {lab}"); ax.text(24.3, y[-1], usd(y[-1], lang) + T(" jt", "M"), va="center", fontsize=7.5, color=col)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"${v:.0f}{T(' jt', 'M')}"))
    ax.set_xlim(1, 24); ax.set_xlabel(T("Bulan setelah TGE", "Months after TGE")); ax.set_ylabel(T("Akumulasi dana\nbuyback & burn", "Cumulative\nbuyback & burn"))
    ax.legend(frameon=False, fontsize=7, loc="upper left", title=T("Skenario (volume spot harian)", "Scenario (daily spot volume)"), title_fontsize=7)
    save(fig, lang, 16)

    # 17 airdrop quotas
    fig, ax = plt.subplots(figsize=(5.9, 2.2)); style(ax)
    q = [8, 12, 17]; cols = [BLUE, LIGHT, LIGHT]
    ax.bar([1, 2, 3], q, color=cols, width=0.55)
    for x, v in zip([1, 2, 3], q): ax.text(x, v + 0.4, f"{'' if x == 1 else T('maks. ', 'max. ')}{v} {T('jt', 'M')}", ha="center", fontsize=8)
    ax.set_xticks([1, 2, 3]); ax.set_xticklabels([T("Sesi 1\nTask X", "Session 1\nX tasks"), T("Sesi 2\nProduk", "Session 2\nProduct"), T("Sesi 3\nProduk berikutnya", "Session 3\nNext product")])
    ax.set_ylim(0, 20); ax.set_ylabel(T("Kuota (juta OXLY)", "Quota (million OXLY)"))
    ax.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=BLUE), plt.Rectangle((0, 0), 1, 1, color=LIGHT)],
              labels=[T("Mulai saat TGE, 2 bulan", "Starts at TGE, 2 months"), T("Waktu belum ditentukan", "Timing not decided yet")], frameon=False, fontsize=7, loc="upper left")
    save(fig, lang, 17)

    # 21 price, 22 market cap
    for n_fig, key, ylab in ((21, "P", T("Estimasi harga OXLY\n(skala log)", "Estimated OXLY price\n(log scale)")),
                             (22, "mcap", T("Estimasi market cap\n(skala log)", "Estimated market cap\n(log scale)"))):
        fig, ax = plt.subplots(figsize=(6.7, 3.0)); style(ax); ax.set_yscale("log")
        for n, col in (("Low", MUTED), ("Base", BLUE), ("High", PURPLE)):
            y = [x[key] for x in SIM[n]]
            ax.plot(ms, y, color=col, lw=1.8, marker="o", ms=2.5, label=n)
            lab = usd(y[-1], lang, 4) if key == "P" else usd(y[-1] / M, lang, 1) + T(" jt", "M")
            if key == "P": lab += f"  ≈{num(y[-1] / P0, lang, 1)}×"
            ax.text(24.4, y[-1], lab, va="center", fontsize=7.5, color=col)
        if key == "P":
            ax.axhline(P0, color="#9aa3b0", lw=0.9, ls="--")
            ax.text(1.2, P0 * 1.12, T("Harga acuan perencanaan $0,025", "Planning reference price $0.025"), fontsize=7, color="#5d6876")
            ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: usd(v, lang, 3 if v < 0.1 else 2)))
        else:
            ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: usd(v / M, lang, 1 if v < M else 0) + T(" jt", "M")))
        ax.set_xticks([1, 6, 12, 18, 24]); ax.set_xlim(1, 24)
        ax.set_xlabel(T("Bulan setelah TGE", "Months after TGE")); ax.set_ylabel(ylab)
        ax.legend(frameon=False, fontsize=7.5, loc="upper left")
        save(fig, lang, n_fig)

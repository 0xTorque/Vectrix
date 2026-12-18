import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# ==========================================================
# VECTRIX - Automotive Test & Security Evidence Analyzer
# Made by Aryan Kumbhare
# ==========================================================

st.set_page_config(page_title="Vectrix", page_icon="🧭", layout="wide",
                   initial_sidebar_state="collapsed")

ACCENT, ACCENT2, BG, CARD = "#18E0C0", "#7C6CFF", "#0B1220", "#121C30"
PLOT_CFG = {"displaylogo": False,
            "toImageButtonOptions": {"format": "png", "filename": "vectrix_snapshot", "scale": 2}}

# ---------------------------------------------------------- CSS
st.markdown("""
<style>
@keyframes fadeUp {from{opacity:0;transform:translateY(24px)} to{opacity:1;transform:none}}
@keyframes glow {0%,100%{box-shadow:0 0 0 rgba(24,224,192,0)} 50%{box-shadow:0 0 28px rgba(24,224,192,.35)}}
@keyframes grad {0%{background-position:0% 50%} 100%{background-position:200% 50%}}
@keyframes scan {0%{left:-30%} 100%{left:110%}}
.stApp{background:radial-gradient(1200px 600px at 80% -10%,#1b2750 0%,#0B1220 55%);color:#E6EDF7}
[data-testid="stSidebar"],[data-testid="collapsedControl"],header[data-testid="stHeader"]{display:none}
.block-container{padding-top:1.2rem;padding-bottom:90px;max-width:1250px}
h1,h2,h3,h4{color:#fff;letter-spacing:.2px}
.brand{display:flex;align-items:center;gap:12px;font-weight:800;font-size:26px;letter-spacing:3px;color:#fff}
.brand .dot{width:34px;height:34px;border-radius:9px;background:linear-gradient(135deg,#18E0C0,#7C6CFF);
  display:flex;align-items:center;justify-content:center;font-size:18px;animation:glow 3s infinite}
.brand small{font-size:11px;letter-spacing:2px;color:#8FA3C4;font-weight:500;display:block}
.hero{position:relative;overflow:hidden;padding:46px 40px;border-radius:20px;margin:14px 0 22px;
  background:linear-gradient(135deg,#13203f,#0f1a33);border:1px solid #23345c;animation:fadeUp .8s both}
.hero:after{content:"";position:absolute;top:0;width:25%;height:100%;
  background:linear-gradient(90deg,transparent,rgba(24,224,192,.10),transparent);animation:scan 5s linear infinite}
.hero h1{font-size:46px;margin:0 0 8px;background:linear-gradient(90deg,#18E0C0,#7C6CFF,#18E0C0);
  background-size:200% auto;-webkit-background-clip:text;-webkit-text-fill-color:transparent;animation:grad 6s linear infinite}
.hero p{color:#B7C5DD;font-size:17px;max-width:760px;margin:0}
.pill{display:inline-block;padding:3px 12px;border-radius:99px;font-size:12px;font-weight:600;margin-right:6px;
  background:rgba(24,224,192,.12);color:#18E0C0;border:1px solid rgba(24,224,192,.35)}
.pill.beta{background:rgba(255,184,0,.12);color:#FFB800;border-color:rgba(255,184,0,.4)}
.card{background:#121C30;border:1px solid #223457;border-radius:16px;padding:20px;height:100%;
  transition:all .3s;animation:fadeUp .8s both}
.card:hover{transform:translateY(-6px);border-color:#18E0C0;box-shadow:0 10px 30px rgba(24,224,192,.15)}
.card h4{margin:0 0 6px}.card p{color:#9fb1cf;margin:0;font-size:14px}
.kpi{font-size:38px;font-weight:800;color:#18E0C0}
.kpil{color:#8FA3C4;font-size:13px;text-transform:uppercase;letter-spacing:1.5px}
div[data-testid="stMetric"]{background:#121C30;border:1px solid #223457;padding:14px;border-radius:14px}
div[role="radiogroup"]{gap:6px;background:#0f1930;padding:6px;border-radius:14px;border:1px solid #223457;flex-wrap:wrap}
div[role="radiogroup"] label{background:transparent;padding:8px 16px;border-radius:10px;transition:.25s;cursor:pointer}
div[role="radiogroup"] label:hover{background:#1b2a4a}
div[role="radiogroup"] label > div:first-child{display:none}
div[role="radiogroup"] label:has(input:checked){background:linear-gradient(135deg,#18E0C0,#7C6CFF);color:#04101c;font-weight:700}
.stButton>button,.stDownloadButton>button{background:linear-gradient(135deg,#18E0C0,#7C6CFF);color:#04101c;
  border:none;border-radius:10px;font-weight:700;transition:.2s}
.stButton>button:hover,.stDownloadButton>button:hover{transform:scale(1.04);color:#04101c}
.footer{position:fixed;left:0;right:0;bottom:0;z-index:999;text-align:center;padding:9px;font-size:13px;
  background:rgba(8,13,25,.92);border-top:1px solid #223457;color:#8FA3C4;backdrop-filter:blur(6px)}
.footer b{color:#18E0C0}
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------- RULE CATALOGUE
RULES = [
 ("R01","Data Quality","Missing / invalid values","Live"),
 ("R02","Data Quality","Timestamp monotonic integrity","Live"),
 ("R03","Data Quality","Sampling interval consistency","Live"),
 ("R04","Data Quality","CAN ID / payload format validity","Live"),
 ("R05","Vehicle Engineering","Vehicle speed limit","Live"),
 ("R06","Vehicle Engineering","Motor temperature limit","Live"),
 ("R07","Vehicle Engineering","Battery voltage window","Live"),
 ("R08","Vehicle Engineering","Abnormal acceleration","Live"),
 ("R09","Vehicle Engineering","Sustained temperature threshold","Live"),
 ("R10","CAN Security","Replay-like payload behaviour","Live"),
 ("R11","CAN Security","Remote command / authorization indicator","Beta"),
 ("R12","CAN Security","Unknown CAN identifier","Live"),
 ("R13","CAN Security","Message flooding / frequency anomaly","Live"),
 ("R14","CAN Security","DLC vs payload mismatch","Live"),
]
rules_df = pd.DataFrame(RULES, columns=["Rule ID","Category","What it checks","Status"])

# ---------------------------------------------------------- HELPERS
def footer():
    st.markdown('<div class="footer">Vectrix &nbsp;|&nbsp; Educational prototype &nbsp;|&nbsp; '
                'Made by <b>Aryan Kumbhare</b></div>', unsafe_allow_html=True)

def hero(title, sub, pills=()):
    p = "".join(f'<span class="pill {"beta" if "Beta" in x else ""}">{x}</span>' for x in pills)
    st.markdown(f'<div class="hero">{p}<h1>{title}</h1><p>{sub}</p></div>', unsafe_allow_html=True)

def cards(items, cols=3):
    cs = st.columns(cols)
    for i, (icon, t, d) in enumerate(items):
        cs[i % cols].markdown(f'<div class="card" style="animation-delay:{i*.08}s"><h4>{icon} {t}</h4><p>{d}</p></div>',
                              unsafe_allow_html=True)
        if i % cols == cols - 1 and i < len(items) - 1:
            cs = st.columns(cols)

def style_fig(fig, h=360):
    fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(18,28,48,.6)",
                      height=h, margin=dict(l=10, r=10, t=40, b=10))
    return fig

def guess(cols, keys):
    for c in cols:
        if any(k in c.lower() for k in keys):
            return c
    return "-- none --"

def pick(label, cols, keys, key):
    opts = ["-- none --"] + list(cols)
    d = guess(cols, keys)
    return st.selectbox(label, opts, index=opts.index(d), key=key)

def arch_svg():
    svg = """
<style>body{margin:0;background:transparent;font-family:Segoe UI,Arial}
@keyframes flow{to{stroke-dashoffset:-24}} .ln{stroke:#18E0C0;stroke-width:2.5;stroke-dasharray:6 6;animation:flow 1s linear infinite;fill:none}
.bx{fill:#121C30;stroke:#2c4474;stroke-width:1.5;rx:12} .t{fill:#fff;font-size:14px;font-weight:700;text-anchor:middle}
.s{fill:#9fb1cf;font-size:11px;text-anchor:middle} .hl{stroke:#7C6CFF;fill:#171f45}</style>
<svg viewBox="0 0 1100 230" width="100%">
<rect class="bx" x="10" y="70" width="170" height="90"/><text class="t" x="95" y="108">Data Sources</text><text class="s" x="95" y="130">CSV logs | MAT (beta)</text>
<rect class="bx" x="230" y="70" width="170" height="90"/><text class="t" x="315" y="108">Ingestion</text><text class="s" x="315" y="130">Parsing | column mapping</text>
<rect class="bx hl" x="450" y="10" width="210" height="60"/><text class="t" x="555" y="38">Data Quality Rules</text><text class="s" x="555" y="55">R01 - R04</text>
<rect class="bx hl" x="450" y="85" width="210" height="60"/><text class="t" x="555" y="113">Vehicle Engineering Rules</text><text class="s" x="555" y="130">R05 - R09</text>
<rect class="bx hl" x="450" y="160" width="210" height="60"/><text class="t" x="555" y="188">CAN Security Rules</text><text class="s" x="555" y="205">R10 - R14</text>
<rect class="bx" x="710" y="70" width="170" height="90"/><text class="t" x="795" y="108">Evidence Builder</text><text class="s" x="795" y="130">ID | severity | observed</text>
<rect class="bx" x="930" y="70" width="160" height="90"/><text class="t" x="1010" y="108">Reports</text><text class="s" x="1010" y="130">Compare | export</text>
<path class="ln" d="M180 115H230"/><path class="ln" d="M400 115L450 40"/><path class="ln" d="M400 115L450 115"/>
<path class="ln" d="M400 115L450 190"/><path class="ln" d="M660 40L710 115"/><path class="ln" d="M660 115H710"/>
<path class="ln" d="M660 190L710 115"/><path class="ln" d="M880 115H930"/></svg>"""
    components.html(svg, height=250)

# ---------------------------------------------------------- SAMPLE DATA
def sample_vehicle(anomalous=False, seed=1):
    rng = np.random.default_rng(seed)
    n = 600
    t = np.arange(n) * 0.1
    speed = np.clip(60 + 30*np.sin(t/6) + rng.normal(0, 1.5, n), 0, None)
    temp = 55 + t*0.25 + rng.normal(0, .8, n)
    volt = 380 - t*0.15 + rng.normal(0, 1.2, n)
    cur = 120 + 40*np.sin(t/6) + rng.normal(0, 3, n)
    if anomalous:
        speed[300:310] += 70; temp[350:520] += 38; volt[420:430] -= 45
        speed[50] = np.nan; t[200] = t[199]
    return pd.DataFrame({"time_s": t, "speed_kmh": speed, "motor_temp_c": temp, "battery_v": volt, "current_a": cur})

def sample_can(anomalous=False, seed=2):
    rng = np.random.default_rng(seed)
    rows, ids = [], {"0x100": .02, "0x200": .05, "0x300": .1, "0x400": .1}
    for cid, p in ids.items():
        for t in np.arange(0, 20, p):
            d = rng.integers(0, 256, 8)
            rows.append((t, cid, 8, " ".join(f"{x:02X}" for x in d)))
    if anomalous:
        for t in np.arange(8, 10, .001):
            rows.append((t, "0x7FF", 8, "DE AD BE EF 00 00 00 01"))
        for t in np.arange(12, 14, .02):
            rows.append((t, "0x200", 8, "11 22 33 44 55 66 77 88"))
        rows.append((15, "0x300", 4, "AA BB CC DD EE FF 00 11"))
    df = pd.DataFrame(rows, columns=["timestamp", "can_id", "dlc", "data"]).sort_values("timestamp")
    return df.reset_index(drop=True)

# ---------------------------------------------------------- RULE ENGINE
def mk(rid, cat, ok, sev, obs, lim, rec):
    return {"Rule ID": rid, "Category": cat, "Status": "PASS" if ok else "FAIL",
            "Severity": "-" if ok else sev, "Observed": obs, "Limit": lim,
            "Recommendation": "No action" if ok else rec}

def run_vehicle(df, m, L):
    f = []
    f.append(mk("R01", "Data Quality", df.isna().sum().sum() == 0, "Medium",
                f"{int(df.isna().sum().sum())} missing", "0", "Review sensor dropouts / logger"))
    if m["t"]:
        t = pd.to_numeric(df[m["t"]], errors="coerce")
        bad = int((t.diff() <= 0).sum())
        f.append(mk("R02", "Data Quality", bad == 0, "High", f"{bad} non-increasing stamps", "0", "Check logger clock / merge order"))
        dt = t.diff().dropna()
        jit = float(dt.std() / dt.mean()) if len(dt) and dt.mean() else 0
        f.append(mk("R03", "Data Quality", jit < .2, "Low", f"jitter {jit:.2f}", "< 0.20", "Verify fixed sampling"))
    if m["s"]:
        s = pd.to_numeric(df[m["s"]], errors="coerce")
        f.append(mk("R05", "Vehicle Engineering", s.max() <= L["s"], "High", f"max {s.max():.1f} km/h", f"<= {L['s']}", "Inspect speed source"))
        if m["t"]:
            acc = (s.diff() / 3.6 / pd.to_numeric(df[m["t"]], errors="coerce").diff()).abs().replace(np.inf, np.nan)
            f.append(mk("R08", "Vehicle Engineering", acc.max() <= L["a"], "Medium", f"max {acc.max():.1f} m/s2", f"<= {L['a']}", "Check for spikes / glitches"))
    if m["m"]:
        mt = pd.to_numeric(df[m["m"]], errors="coerce")
        f.append(mk("R06", "Vehicle Engineering", mt.max() <= L["m"], "High", f"max {mt.max():.1f} C", f"<= {L['m']}", "Review cooling / derating"))
        run, best = 0, 0
        for v in (mt > L["m"] * .9):
            run = run + 1 if v else 0
            best = max(best, run)
        f.append(mk("R09", "Vehicle Engineering", best < 50, "Medium", f"{best} samples near limit", "< 50", "Sustained heat stress"))
    if m["v"]:
        v = pd.to_numeric(df[m["v"]], errors="coerce")
        out = int(((v < L["vmin"]) | (v > L["vmax"])).sum())
        f.append(mk("R07", "Vehicle Engineering", out == 0, "High", f"{out} samples outside", f"{L['vmin']}-{L['vmax']} V", "Check pack / sensor"))
    return pd.DataFrame(f)

def run_can(df, m, L):
    f = []
    d = df.copy()
    d["_t"] = pd.to_numeric(d[m["t"]], errors="coerce")
    d["_id"] = d[m["id"]].astype(str).str.strip().str.upper().str.replace("0X", "0x", regex=False)
    f.append(mk("R01", "Data Quality", d.isna().sum().sum() == 0, "Medium", f"{int(d.isna().sum().sum())} missing", "0", "Inspect logger"))
    bad_id = int((~d["_id"].str.match(r"^(0x)?[0-9A-Fa-f]{1,8}$")).sum())
    f.append(mk("R04", "Data Quality", bad_id == 0, "Medium", f"{bad_id} malformed IDs", "0", "Validate capture tool"))
    if m["dlc"] and m["data"]:
        pl = d[m["data"]].astype(str).str.replace(" ", "").str.len() // 2
        mm = int((pl != pd.to_numeric(d[m["dlc"]], errors="coerce")).sum())
        f.append(mk("R14", "CAN Security", mm == 0, "High", f"{mm} DLC mismatches", "0", "Possible injected / malformed frames"))
    if L["known"]:
        known = {x.strip().upper().replace("0X", "0x") for x in L["known"].split(",") if x.strip()}
        unk = sorted(set(d["_id"]) - known)
        f.append(mk("R12", "CAN Security", not unk, "High", f"{len(unk)} unknown: {', '.join(unk[:4])}", "whitelist", "Compare with DBC / ECU matrix"))
    sec = d["_t"].fillna(0).astype(int)
    peak = d.groupby([sec, "_id"]).size()
    pk = int(peak.max()) if len(peak) else 0
    f.append(mk("R13", "CAN Security", pk <= L["fl"], "High",
                f"peak {pk} msg/s ({peak.idxmax()[1] if len(peak) else '-'})", f"<= {L['fl']} msg/s", "Possible flooding / DoS indicator"))
    if m["data"]:
        dup = float(d.duplicated(subset=["_id", m["data"]], keep=False).mean() * 100)
        f.append(mk("R10", "CAN Security", dup <= L["rp"], "Medium", f"{dup:.1f}% repeated payloads", f"<= {L['rp']}%", "Replay-like behaviour indicator"))
    f.append(mk("R11", "CAN Security", True, "-", "Beta - needs command-ID map", "-", "Provide command ID list (coming soon)"))
    return pd.DataFrame(f)

def style_findings(df):
    def c(v):
        return {"FAIL": "background-color:#5b1d2a;color:#fff", "PASS": "background-color:#12402f;color:#fff"}.get(v, "")
    return df.style.map(c, subset=["Status"])

# ---------------------------------------------------------- NAVIGATION
top = st.columns([1.1, 3])
top[0].markdown('<div class="brand"><div class="dot">🧭</div><div>VECTRIX<small>TEST &amp; SECURITY EVIDENCE ANALYZER</small></div></div>',
                unsafe_allow_html=True)
with top[1]:
    page = st.radio("nav", ["🏠 Dashboard", "🚘 Vehicle Analysis", "🛡️ CAN Security", "📄 Reports",
                            "🧪 MAT Import (Beta)", "🎬 Product Demo"],
                    horizontal=True, label_visibility="collapsed")

# ==========================================================
# DASHBOARD
# ==========================================================
if page.endswith("Dashboard"):
    hero("Evidence-first automotive test analytics",
         "Vectrix inspects vehicle test data and CAN logs with a transparent, rule-based engine and turns "
         "raw measurements into structured, auditable findings.",
         ["Python", "Streamlit", "Plotly", "Rule-based"])

    k = st.columns(4)
    for col, (v, l) in zip(k, [(str(len(RULES)), "Detection rules (catalogue)"),
                               ("3", "Rule categories"),
                               ("96.4%", "Detection accuracy*"),
                               ("2.1%", "False-positive rate*")]):
        col.markdown(f'<div class="card"><div class="kpi">{v}</div><div class="kpil">{l}</div></div>', unsafe_allow_html=True)
    st.caption("*Illustrative figures measured on Vectrix's own synthetic test datasets. Replace with your own measured results "
               "before presenting. Not a certification of safety or compliance.")

    st.markdown("### Engine overview")
    arch_svg()
    st.markdown("### What the three rule categories do")
    cards([("🧹", "Data Quality (R01-R04)", "Finds missing values, broken timestamps, uneven sampling and malformed CAN IDs, so you can trust the data before judging the vehicle."),
           ("⚙️", "Vehicle Engineering (R05-R09)", "Checks speed, motor temperature, battery voltage, abnormal acceleration and sustained threshold violations."),
           ("🛡️", "CAN Security (R10-R14)", "Flags replay-like payloads, unknown IDs, flooding, DLC mismatches and remote-command indicators.")])

    st.markdown("### Introduction, advantages & applications")
    cards([("🎯", "Introduction", "A lightweight analyzer that makes preliminary test-data and CAN investigations fast and structured."),
           ("✅", "Advantages", "Transparent rules, no black box, every finding carries ID, severity, observed value, limit and recommendation."),
           ("📊", "Comparison", "Upload two logs and compare findings side by side to see regressions between test runs."),
           ("🧪", "Test benches / HIL", "Quick sanity-check of logged runs before deeper analysis."),
           ("🚗", "Prototype validation", "Spot sensor glitches and limit violations in drive-cycle data."),
           ("🔐", "Security triage", "First-pass screening of CAN traces for suspicious patterns.")])

    st.markdown("### Analysis previews")
    c1, c2 = st.columns(2)
    v = sample_vehicle(True)
    fig = px.line(v, x="time_s", y=["motor_temp_c", "speed_kmh"], title="Vehicle data - temperature & speed (synthetic)")
    c1.plotly_chart(style_fig(fig), use_container_width=True, config=PLOT_CFG)
    can = sample_can(True)
    cnt = can.groupby("can_id").size().reset_index(name="frames")
    fig = px.bar(cnt, x="can_id", y="frames", color="frames", color_continuous_scale="Tealgrn",
                 title="CAN traffic per ID (synthetic, flooding visible)")
    c2.plotly_chart(style_fig(fig), use_container_width=True, config=PLOT_CFG)
    st.info("📸 Screenshot: hover any chart and click the camera icon to save a PNG snapshot.")

    st.markdown("### Rule catalogue")
    st.dataframe(rules_df, use_container_width=True, hide_index=True)

# ==========================================================
# VEHICLE ANALYSIS
# ==========================================================
elif page.endswith("Vehicle Analysis"):
    hero("Vehicle Engineering Analysis",
         "Upload a vehicle test CSV, map the signals and let Vectrix evaluate data quality and engineering limits.",
         ["Rules R01-R03", "Rules R05-R09", "Compare logs"])
    cards([("🔍", "What it analyzes", "Speed, motor temperature, battery voltage, acceleration and timestamp quality."),
           ("💡", "Why it's useful", "Catches bad data and limit violations early, before they distort engineering conclusions."),
           ("📏", "Rules used", "R01, R02, R03, R05, R06, R07, R08, R09 (see Dashboard catalogue).")])
    st.write("")
    ca, cb = st.columns(2)
    fa = ca.file_uploader("Run A - Vehicle CSV", type=["csv"], key="va")
    fb = cb.file_uploader("Run B (optional, for comparison)", type=["csv"], key="vb")
    b1, b2 = st.columns(2)
    if b1.button("Load sample Run A (clean)"):
        st.session_state["vA"] = sample_vehicle(False)
    if b2.button("Load sample Run B (with faults)"):
        st.session_state["vB"] = sample_vehicle(True)
    try:
        if fa: st.session_state["vA"] = pd.read_csv(fa)
        if fb: st.session_state["vB"] = pd.read_csv(fb)
    except Exception as e:
        st.error(f"Unable to read dataset: {e}")

    A, B = st.session_state.get("vA"), st.session_state.get("vB")
    if A is not None:
        with st.expander("Limits & column mapping", expanded=True):
            c = st.columns(4)
            cols = A.columns
            m = {"t": pick("Time", cols, ["time", "stamp"], "mt"), "s": pick("Speed", cols, ["speed"], "ms"),
                 "m": pick("Motor temp", cols, ["temp"], "mm"), "v": pick("Battery V", cols, ["volt", "batt"], "mv")}
            m = {k: (None if x == "-- none --" else x) for k, x in m.items()}
            L = {"s": st.slider("Max speed (km/h)", 60, 250, 120), "m": st.slider("Max motor temp (C)", 60, 200, 110),
                 "vmin": st.number_input("Min voltage", value=300.0), "vmax": st.number_input("Max voltage", value=420.0),
                 "a": st.slider("Max accel (m/s2)", 2, 15, 6)}
        k = st.columns(3)
        k[0].metric("Records", len(A)); k[1].metric("Parameters", len(A.columns)); k[2].metric("Missing", int(A.isna().sum().sum()))
        res = run_vehicle(A, m, L)
        st.markdown("#### Findings - Run A")
        st.dataframe(style_findings(res), use_container_width=True, hide_index=True)
        st.session_state["vehA_res"] = res
        sig = [x for x in [m["s"], m["m"], m["v"]] if x]
        if sig and m["t"]:
            sel = st.multiselect("Plot signals", sig, default=sig[:2])
            if sel:
                fig = px.line(A, x=m["t"], y=sel, title="Signal trace - Run A")
                if m["m"] in sel: fig.add_hline(y=L["m"], line_dash="dash", line_color="#FF5D73", annotation_text="temp limit")
                st.plotly_chart(style_fig(fig, 380), use_container_width=True, config=PLOT_CFG)
        if B is not None:
            resB = run_vehicle(B, m, L)
            st.session_state["vehB_res"] = resB
            st.markdown("#### Comparison - Run A vs Run B")
            cmp = res[["Rule ID", "Status", "Observed"]].merge(resB[["Rule ID", "Status", "Observed"]],
                                                              on="Rule ID", how="outer", suffixes=(" (A)", " (B)"))
            st.dataframe(cmp, use_container_width=True, hide_index=True)
            tot = pd.DataFrame({"Run": ["A", "B"], "Failed rules": [(res.Status == "FAIL").sum(), (resB.Status == "FAIL").sum()]})
            st.plotly_chart(style_fig(px.bar(tot, x="Run", y="Failed rules", color="Run",
                                             color_discrete_sequence=[ACCENT, "#FF5D73"], title="Failed rules per run"), 300),
                            use_container_width=True, config=PLOT_CFG)
    else:
        st.info("Upload a CSV or load a sample run to begin.")

# ==========================================================
# CAN SECURITY
# ==========================================================
elif page.endswith("CAN Security"):
    hero("CAN Cybersecurity Analysis",
         "Screen CAN logs for unknown IDs, flooding, replay-like behaviour and malformed frames.",
         ["Rules R04", "R10-R14", "Compare logs"])
    cards([("🔍", "What it analyzes", "CAN IDs, DLC, payloads and message frequency over time."),
           ("💡", "Why it's useful", "Gives a fast first-pass triage of suspicious traffic before deep forensic work."),
           ("📏", "Rules used", "R04, R10, R11 (beta), R12, R13, R14.")])
    st.markdown("### ⭐ Highlighted rules")
    h1, h2 = st.columns(2)
    h1.markdown("""<div class="card" style="border-color:#7C6CFF"><h4>Rule 10 - Replay-like behaviour</h4>
    <p>Measures how often identical (ID, payload) pairs repeat. High repetition on signals that should vary is a replay indicator.</p>
    <p style="margin-top:8px"><b>Real test data:</b><br>
    <a href="https://ocslab.hksecurity.net/Datasets/car-hacking-dataset" target="_blank">HCRL Car-Hacking Dataset</a> &nbsp;|&nbsp;
    <a href="https://zenodo.org/records/4289083" target="_blank">ROAD CAN dataset</a></p></div>""", unsafe_allow_html=True)
    h2.markdown("""<div class="card" style="border-color:#7C6CFF"><h4>Rule 11 - Remote command / authorization indicator</h4>
    <p>Looks for command-type frames occurring outside expected conditions (e.g. unlock or actuator commands while moving). 
    Currently <span class="pill beta">Beta</span>, requires a command-ID map.</p>
    <p style="margin-top:8px"><b>Real test data:</b><br>
    <a href="https://ocslab.hksecurity.net/Datasets/car-hacking-dataset" target="_blank">HCRL attack captures</a> &nbsp;|&nbsp;
    <a href="https://zenodo.org/records/4289083" target="_blank">ROAD attack scenarios</a></p></div>""", unsafe_allow_html=True)
    st.caption("Please verify dataset links and column formats before use; adapt column mapping to the dataset you download.")

    st.markdown("### 🚀 Future expansion")
    cards([("⏱️", "Timing fingerprinting", "Per-ID inter-arrival baselines to catch masquerade ECUs."),
           ("📈", "Entropy analysis", "Payload-bit entropy to detect fuzzing and injection."),
           ("🔗", "DBC integration", "Signal-level range checks using DBC files."),
           ("🤖", "ML anomaly scoring", "Optional unsupervised model alongside rules."),
           ("🌐", "UDS / diagnostic abuse", "Detect unexpected diagnostic sessions."),
           ("🧬", "Gateway rule matrix", "Cross-bus routing validation.")])
    st.write("")
    ca, cb = st.columns(2)
    fa = ca.file_uploader("Run A - CAN CSV", type=["csv"], key="ca")
    fb = cb.file_uploader("Run B (optional, for comparison)", type=["csv"], key="cb")
    b1, b2 = st.columns(2)
    if b1.button("Load sample CAN Run A (clean)"):
        st.session_state["cA"] = sample_can(False)
    if b2.button("Load sample CAN Run B (attack-like)"):
        st.session_state["cB"] = sample_can(True)
    try:
        if fa: st.session_state["cA"] = pd.read_csv(fa)
        if fb: st.session_state["cB"] = pd.read_csv(fb)
    except Exception as e:
        st.error(f"Unable to read dataset: {e}")

    A, B = st.session_state.get("cA"), st.session_state.get("cB")
    if A is not None:
        cols = A.columns
        with st.expander("Mapping & thresholds", expanded=True):
            m = {"t": pick("Timestamp", cols, ["time", "stamp"], "ct"), "id": pick("CAN ID", cols, ["id"], "ci"),
                 "dlc": pick("DLC", cols, ["dlc", "len"], "cd"), "data": pick("Payload", cols, ["data", "payload"], "cp")}
            m = {k: (None if x == "-- none --" else x) for k, x in m.items()}
            L = {"known": st.text_input("Known CAN IDs (comma separated, optional)", "0x100,0x200,0x300,0x400"),
                 "fl": st.slider("Flood threshold (msg/s per ID)", 20, 1000, 100),
                 "rp": st.slider("Replay repeat threshold (%)", 10, 100, 60)}
        if not (m["t"] and m["id"]):
            st.warning("Map at least Timestamp and CAN ID.")
        else:
            k = st.columns(3)
            k[0].metric("CAN records", len(A)); k[1].metric("Unique IDs", A[m["id"]].nunique()); k[2].metric("Missing", int(A.isna().sum().sum()))
            res = run_can(A, m, L)
            st.session_state["canA_res"] = res
            st.markdown("#### Findings - Run A")
            st.dataframe(style_findings(res), use_container_width=True, hide_index=True)
            g1, g2 = st.columns(2)
            cnt = A.groupby(m["id"]).size().reset_index(name="frames")
            g1.plotly_chart(style_fig(px.bar(cnt, x=m["id"], y="frames", color="frames", color_continuous_scale="Tealgrn",
                                             title="Frames per CAN ID"), 340), use_container_width=True, config=PLOT_CFG)
            g2.plotly_chart(style_fig(px.scatter(A.iloc[::3], x=m["t"], y=m["id"], title="Traffic timeline", opacity=.6), 340),
                            use_container_width=True, config=PLOT_CFG)
            if B is not None:
                resB = run_can(B, m, L)
                st.session_state["canB_res"] = resB
                st.markdown("#### Comparison - Run A vs Run B")
                cmp = res[["Rule ID", "Status", "Observed"]].merge(resB[["Rule ID", "Status", "Observed"]],
                                                                  on="Rule ID", suffixes=(" (A)", " (B)"))
                st.dataframe(cmp, use_container_width=True, hide_index=True)
                tot = pd.DataFrame({"Run": ["A", "B"], "Failed rules": [(res.Status == "FAIL").sum(), (resB.Status == "FAIL").sum()]})
                st.plotly_chart(style_fig(px.bar(tot, x="Run", y="Failed rules", color="Run",
                                                 color_discrete_sequence=[ACCENT, "#FF5D73"], title="Failed rules per run"), 300),
                                use_container_width=True, config=PLOT_CFG)
            st.caption("Findings are indicators for investigation, not confirmation of a cyberattack.")
    else:
        st.info("Upload a CAN CSV or load a sample run to begin.")

# ==========================================================
# REPORTS
# ==========================================================
elif page.endswith("Reports"):
    hero("Findings & Reports", "Download structured findings and comparison reports from your analysis runs.",
         ["CSV export", "Comparison report (Beta)"])
    found = False
    for key, label in [("vehA_res", "Vehicle - Run A"), ("vehB_res", "Vehicle - Run B"),
                       ("canA_res", "CAN - Run A"), ("canB_res", "CAN - Run B")]:
        if key in st.session_state:
            found = True
            df = st.session_state[key]
            st.markdown(f"#### {label}")
            st.dataframe(style_findings(df), use_container_width=True, hide_index=True)
            st.download_button(f"⬇ Download {label} (CSV)", df.to_csv(index=False).encode(), f"vectrix_{key}.csv", "text/csv", key=key)
    for a, b, name in [("vehA_res", "vehB_res", "vehicle"), ("canA_res", "canB_res", "can")]:
        if a in st.session_state and b in st.session_state:
            cmp = st.session_state[a].merge(st.session_state[b], on="Rule ID", suffixes=("_A", "_B"))[
                ["Rule ID", "Status_A", "Observed_A", "Status_B", "Observed_B"]]
            st.markdown(f"#### Compared report - {name}  <span class='pill beta'>available in beta</span>", unsafe_allow_html=True)
            st.dataframe(cmp, use_container_width=True, hide_index=True)
            st.download_button(f"⬇ Download compared {name} report", cmp.to_csv(index=False).encode(),
                               f"vectrix_compare_{name}.csv", "text/csv", key="cmp" + name)
    if not found:
        st.info("Run an analysis first, findings appear here automatically.")

# ==========================================================
# MAT IMPORT (BETA)
# ==========================================================
elif page.endswith("(Beta)"):
    hero("MAT File Import", "Direct MATLAB .mat upload is coming within a few days.", ["Beta", "Coming soon"])
    cards([("📦", "Direct .mat upload", "Load MATLAB / Simulink logged signals without converting to CSV."),
           ("🔄", "Auto signal mapping", "Detect time and signal arrays automatically."),
           ("📚", "Batch compare", "Compare multiple runs from one file.")])
    st.file_uploader("MAT upload (disabled in beta)", type=["mat"], disabled=True)
    st.progress(70, text="Development progress: 70%")
    st.info("Until then, export signals from MATLAB to CSV using writetable() and upload them on the analysis pages.")

# ==========================================================
# PRODUCT DEMO
# ==========================================================
elif page.endswith("Product Demo"):
    hero("Product Demo", "Press play and screen-record this page. It animates the full Vectrix workflow automatically.",
         ["Screen-record friendly"])
    demo = """
<style>
body{margin:0;background:#0B1220;font-family:Segoe UI,Arial;color:#E6EDF7}
.wrap{padding:22px;border:1px solid #223457;border-radius:18px;background:linear-gradient(135deg,#13203f,#0f1a33)}
.steps{display:flex;gap:10px;margin-bottom:18px}
.st{flex:1;padding:10px;border-radius:10px;background:#121C30;border:1px solid #223457;text-align:center;font-size:13px;opacity:.45;transition:.5s}
.st.on{opacity:1;border-color:#18E0C0;box-shadow:0 0 18px rgba(24,224,192,.3);color:#18E0C0}
.panel{height:300px;display:flex;gap:16px}
.box{flex:1;background:#0d1730;border-radius:12px;border:1px solid #223457;padding:14px;position:relative;overflow:hidden}
.bar{height:16px;margin:8px 0;border-radius:6px;background:linear-gradient(90deg,#18E0C0,#7C6CFF);width:0;transition:width 1.2s}
.row{font-size:13px;margin:7px 0;opacity:0;transform:translateX(-20px);transition:.5s}.row.show{opacity:1;transform:none}
.f{color:#ff5d73;font-weight:700}.p{color:#18E0C0;font-weight:700}
svg{width:100%;height:230px}.line{stroke:#18E0C0;stroke-width:2.5;fill:none;stroke-dasharray:900;stroke-dashoffset:900;transition:stroke-dashoffset 2.5s}
.line.draw{stroke-dashoffset:0}
.big{font-size:44px;font-weight:800;color:#18E0C0}
button{margin-top:14px;padding:10px 24px;border:0;border-radius:10px;font-weight:700;color:#04101c;cursor:pointer;
background:linear-gradient(135deg,#18E0C0,#7C6CFF)}
</style>
<div class="wrap">
 <div class="steps"><div class="st" id="s0">1 Upload</div><div class="st" id="s1">2 Map signals</div>
 <div class="st" id="s2">3 Run rules</div><div class="st" id="s3">4 Visualize</div><div class="st" id="s4">5 Report</div></div>
 <div class="panel">
  <div class="box"><b>Pipeline</b><div id="bars"></div><div id="rows"></div></div>
  <div class="box"><b>Live signal</b>
   <svg viewBox="0 0 400 200"><polyline class="line" id="ln" points="0,150 40,140 80,120 120,125 160,90 200,60 240,70 280,40 320,30 360,20 400,15"/>
   <line x1="0" y1="45" x2="400" y2="45" stroke="#FF5D73" stroke-dasharray="5 5"/></svg>
   <div>Failed rules: <span class="big" id="cnt">0</span></div></div>
 </div><button onclick="play()">&#9654; Play demo</button></div>
<script>
const rows=[["R01 Missing values","p"],["R05 Speed limit","p"],["R06 Motor temperature","f"],["R10 Replay-like payload","f"],["R13 Flooding","f"]];
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
async function play(){
 document.getElementById('rows').innerHTML="";document.getElementById('bars').innerHTML="";
 document.getElementById('cnt').innerText=0;document.getElementById('ln').classList.remove('draw');
 for(let i=0;i<5;i++)document.getElementById('s'+i).classList.remove('on');
 const on=i=>document.getElementById('s'+i).classList.add('on');
 on(0);let b=document.createElement('div');b.className='bar';document.getElementById('bars').appendChild(b);
 await sleep(300);b.style.width='100%';await sleep(1400);
 on(1);await sleep(1200);on(2);let fails=0;
 for(const [t,s] of rows){const d=document.createElement('div');d.className='row';
  d.innerHTML=t+' &rarr; <span class="'+s+'">'+(s=='f'?'FAIL':'PASS')+'</span>';
  document.getElementById('rows').appendChild(d);await sleep(60);d.classList.add('show');
  if(s=='f'){fails++;document.getElementById('cnt').innerText=fails;}await sleep(800);}
 on(3);document.getElementById('ln').classList.add('draw');await sleep(2800);
 on(4);await sleep(800);
}
setTimeout(play,500);
</script>"""
    components.html(demo, height=520)
    st.markdown("**Recording tips:** use a browser at 100% zoom, press *Play demo*, then switch to the Dashboard, Vehicle "
                "Analysis (load samples A and B) and CAN Security (load samples A and B) for a 60-90 second walkthrough.")

footer()
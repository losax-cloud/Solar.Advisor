import streamlit as st
import numpy as np
import base64

# ── แปลงรูปเป็น base64 ──
def get_b64(path):
    try:
        with open(path, "rb") as f:
            return base64.b64encode(f.read()).decode()
    except:
        return None

st.set_page_config(page_title="Solar Advisor", layout="wide",
                   initial_sidebar_state="collapsed")

# ── LOGIN SYSTEM (ชุดเดียว) ──────────────────────────────────
USER_CREDENTIALS = {
    "kmitl": "123456",
}

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# ── LOGIN PAGE ────────────────────────────────────────────────
if not st.session_state.logged_in:

    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Kanit:wght@300;400;500;600;700&display=swap');
    html, body, [class*="css"] {
        font-family: 'Kanit', sans-serif !important;
    }
    /* ซ่อนของ Streamlit */
    #MainMenu, footer, header { visibility: hidden; }

    /* พื้นหลัง login */
    .stApp {
        background: linear-gradient(135deg, #1a1a2e 0%, #0f3460 60%, #16213e 100%) !important;
    }

    /* กำจัด border/box จาก Streamlit widgets ทั้งหมดใน login */
    .stTextInput > div > div {
        border: none !important;
        box-shadow: none !important;
        background: transparent !important;
    }
    /* input field */
    .stTextInput input {
        background: rgba(255,255,255,0.95) !important;
        border: 1.5px solid rgba(255,255,255,0.4) !important;
        border-radius: 10px !important;
        color: #1a1a1a !important;
        font-size: 15px !important;
        padding: 10px 14px !important;
        box-shadow: none !important;
    }
    .stTextInput input:focus {
        border-color: #FFD166 !important;
        box-shadow: 0 0 0 2px rgba(255,209,102,0.3) !important;
        outline: none !important;
    }
    .stTextInput input::placeholder { color: #aaa !important; }
    .stTextInput label { color: rgba(255,255,255,0.75) !important; font-size: 13px !important; font-weight: 500 !important; }

    /* ปุ่ม login */
    .stButton > button {
        background: #FFD166 !important;
        color: #1a1a1a !important;
        border: none !important;
        border-radius: 10px !important;
        font-weight: 700 !important;
        font-size: 16px !important;
        height: 48px !important;
        width: 100% !important;
        box-shadow: none !important;
        margin-top: 8px !important;
    }
    .stButton > button:hover {
        background: #f5b700 !important;
        transform: translateY(-1px);
    }

    /* กำจัด form border ที่ Streamlit render */
    [data-testid="stForm"] {
        border: none !important;
        padding: 0 !important;
        box-shadow: none !important;
        background: transparent !important;
    }
    section[data-testid="stSidebar"] { display: none; }
    </style>
    """, unsafe_allow_html=True)

    # Layout: จัดกึ่งกลาง 3 คอลัมน์
    _, center, _ = st.columns([1, 1.2, 1])
    with center:
        st.markdown("<div style='height:80px'></div>", unsafe_allow_html=True)

        # โลโก้ + ชื่อ
        logo_b64_login = get_b64("kmitl_logo.png")
        if logo_b64_login:
            st.markdown(
                f'<div style="text-align:center;margin-bottom:12px;">'
                f'<img src="data:image/png;base64,{logo_b64_login}" width="90" '
                f'style="filter:drop-shadow(0 0 12px rgba(255,209,102,0.4));"></div>',
                unsafe_allow_html=True
            )

        st.markdown("""
        <div style="text-align:center;margin-bottom:28px;">
            <div style="font-size:28px;font-weight:700;color:#fff;letter-spacing:1px;">
                ☀️ Solar Advisor
            </div>
            <div style="font-size:13px;color:rgba(255,255,255,0.5);margin-top:4px;">
                PEA Solar AI — กรุณาเข้าสู่ระบบ
            </div>
        </div>
        """, unsafe_allow_html=True)

        username = st.text_input("Username", placeholder="กรอก Username")
        password = st.text_input("Password", type="password", placeholder="กรอก Password")

        if st.button("เข้าสู่ระบบ", use_container_width=True):
            if username in USER_CREDENTIALS and USER_CREDENTIALS[username] == password:
                st.session_state.logged_in = True
                st.rerun()
            else:
                st.markdown("""
                <div style="background:rgba(239,68,68,0.15);border:1px solid rgba(239,68,68,0.4);
                     border-radius:8px;padding:10px 14px;color:#fca5a5;font-size:13px;
                     text-align:center;margin-top:8px;">
                    ❌ Username หรือ Password ไม่ถูกต้อง
                </div>
                """, unsafe_allow_html=True)

        st.markdown("""
        <div style="text-align:center;margin-top:20px;font-size:12px;color:rgba(255,255,255,0.3);">
            © 2026 KMITL · Solar Advisor
        </div>
        """, unsafe_allow_html=True)

    st.stop()

# ─────────────────────────────────────────────────────────────
# โหลดรูปภาพ (หลัง login ผ่านแล้ว)
# ─────────────────────────────────────────────────────────────
logo_b64 = get_b64("kmitl_logo.png")
bg_b64   = get_b64("house_bg.jpg")

if bg_b64:
    bg_url = f"url('data:image/jpeg;base64,{bg_b64}')"
else:
    bg_url = "none"

# ─────────────────────────────────────────────────────────────
# CSS หลัก
# ─────────────────────────────────────────────────────────────
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Kanit:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {{
    font-family: 'Kanit', sans-serif !important;
    color: #1a1a1a;
}}

.stApp {{
    background-color: #eef2f7 !important;
    background-image: {bg_url} !important;
    background-size: cover !important;
    background-position: center !important;
    background-attachment: fixed !important;
}}

.stApp::after {{
    content: "";
    position: fixed; top:0; left:0; width:100%; height:100%;
    background: rgba(238,242,247,0.91);
    z-index: 0;
    pointer-events: none;
}}

.block-container {{
    position: relative;
    z-index: 1;
    padding-top: 1.2rem !important;
    padding-bottom: 0.5rem !important;
}}

#MainMenu, footer, header {{ visibility: hidden; }}

.kmitl-logo {{
    position: fixed; top:12px; right:18px;
    z-index: 9999; opacity:0.85;
    pointer-events: none;
}}

.icard {{
    background: rgba(255,255,255,0.96);
    border: 2px solid #1a1a1a;
    border-radius: 13px;
    padding: 10px 14px 7px;
    text-align: center;
    box-shadow: 3px 3px 0 #1a1a1a;
    margin-bottom: 6px;
}}
.icard-label {{
    font-size: 11.5px; font-weight: 500; color: #777;
    margin-bottom: 1px; line-height: 1.4;
}}
.icard-val {{
    font-size: 34px; font-weight: 700; color: #E76F51;
    line-height: 1.15; margin: 0;
}}

.stButton > button {{
    border: 2px solid #1a1a1a !important;
    border-radius: 9px !important;
    font-weight: 700 !important;
    height: 40px !important;
    width: 100% !important;
    background: #fff !important;
    color: #1a1a1a !important;
    font-size: 18px !important;
    padding: 0 !important;
    box-shadow: 2px 2px 0 #1a1a1a !important;
    transition: all 0.1s ease !important;
}}
.stButton > button:hover {{
    background: #1a1a1a !important;
    color: #fff !important;
    transform: translate(1px,1px);
    box-shadow: 1px 1px 0 #1a1a1a !important;
}}

.main-btn .stButton > button {{
    background: #FFD166 !important;
    height: 56px !important;
    font-size: 17px !important;
    box-shadow: 4px 4px 0 #1a1a1a !important;
    border: 2px solid #1a1a1a !important;
    color: #1a1a1a !important;
}}
.main-btn .stButton > button:hover {{
    background: #f5b700 !important;
    transform: translate(2px,2px);
    box-shadow: 2px 2px 0 #1a1a1a !important;
}}

.rcard {{
    background: rgba(255,255,255,0.97);
    border: 2px solid #1a1a1a;
    border-radius: 13px;
    padding: 15px 12px 11px;
    text-align: center;
    box-shadow: 3px 3px 0 #1a1a1a;
    margin-bottom: 10px;
}}
.rcard-label {{ font-size: 12px; font-weight:500; color:#888; margin-bottom:4px; }}
.rcard-val   {{ font-size: 30px; font-weight:700; line-height:1.1; }}
.rcard-unit  {{ font-size: 13px; color:#aaa; margin-top:2px; }}

.hero-box {{
    background: linear-gradient(135deg,#1a1a2e,#0f3460);
    border-radius:16px; padding:22px 20px; color:#fff;
    text-align:center; border:2px solid #111;
    box-shadow:5px 5px 0 #111; margin-bottom:12px;
}}

.pb-box {{
    background:rgba(255,255,255,0.97); border:2px solid #1a1a1a;
    border-radius:13px; padding:18px;
    box-shadow:3px 3px 0 #1a1a1a; margin-bottom:10px;
}}

.page-title {{ font-size:26px; font-weight:700; margin:0 0 12px; }}
[data-testid="stSlider"] {{ padding: 0 2px; }}
</style>
""", unsafe_allow_html=True)

# โลโก้
if logo_b64:
    st.markdown(
        f'<div class="kmitl-logo">'
        f'<img src="data:image/png;base64,{logo_b64}" width="125"></div>',
        unsafe_allow_html=True
    )

# ─────────────────────────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────────────────────────
_def = {'page':'home','bill':0,'ratio':50,
        'air':0,'base':0,'heavy':0,'ev':0,'w':0,'l':0,'phase':'1 เฟส (Single Phase)'}
for k, v in _def.items():
    if k not in st.session_state:
        st.session_state[k] = v

def upd(key, d, lo, hi):
    st.session_state[key] = int(np.clip(st.session_state[key] + d, lo, hi))

def go(page):
    st.session_state.page = page
    st.rerun()

def logout():
    for k in list(st.session_state.keys()):
        del st.session_state[k]
    st.rerun()

# ─────────────────────────────────────────────────────────────
# HELPER : card + ➖ ซ้าย | spacer | ➕ ขวา
# ─────────────────────────────────────────────────────────────
def pm_card(label, key, lo, hi, kp=None):
    k = kp or key
    val = st.session_state[key]
    st.markdown(f'''<div class="icard">
        <div class="icard-label">{label}</div>
        <div class="icard-val">{val}</div>
    </div>''', unsafe_allow_html=True)
    cl, _, cr = st.columns([1, 13, 1])
    with cl:
        if st.button("➖", key=f"{k}_m"):
            upd(key, -1, lo, hi); st.rerun()
    with cr:
        if st.button("➕", key=f"{k}_p"):
            upd(key, 1, lo, hi); st.rerun()

# ── Logout button (แสดงทุกหน้า) ──────────────────────────────
top_l, top_r = st.columns([9, 1])
with top_r:
    if st.button("🚪 ออก", key="logout_btn"):
        logout()

# ─────────────────────────────────────────────────────────────
# หน้า 1 : HOME
# ─────────────────────────────────────────────────────────────
if st.session_state.page == 'home':

    st.markdown('<p class="page-title">☀️ Solar Advisor</p>', unsafe_allow_html=True)

    # ── แถว 1: ค่าไฟ (เต็มความกว้าง) ──────────────────────────
    st.markdown(f'''<div class="icard">
        <div class="icard-label">ค่าไฟฟ้าเฉลี่ยต่อเดือน (บาท)</div>
        <div class="icard-val">{st.session_state.bill:,.0f}</div>
    </div>''', unsafe_allow_html=True)
    bc1, _, bc2 = st.columns([1, 18, 1])
    with bc1:
        if st.button("➖", key="b_m"): upd('bill', -500, 0, 50000); st.rerun()
    with bc2:
        if st.button("➕", key="b_p"): upd('bill', 500, 0, 50000); st.rerun()
    st.slider("", 0, 50000, step=500, key="bill", label_visibility="collapsed")

    # ── แถว 2: สัดส่วนใช้ไฟกลางวัน ────────────────────────────
    st.markdown(f'''<div class="icard">
        <div class="icard-label">สัดส่วนการใช้ไฟในเวลากลางวัน</div>
        <div class="icard-val">{st.session_state.ratio}%</div>
    </div>''', unsafe_allow_html=True)
    st.slider("", 0, 100, key="ratio", label_visibility="collapsed")

    # ── แถว 3: แอร์ + โหลดพื้นฐาน ─────────────────────────────
    r3a, r3b = st.columns(2)
    with r3a:
        pm_card("จำนวนเครื่องปรับอากาศ (แอร์)", "air", 0, 20, kp="air")
    with r3b:
        pm_card("อุปกรณ์ไฟฟ้าพื้นฐาน (ตัวคูณ)", "base", 0, 20, kp="base")

    # ── แถว 4: โหลดหนัก + EV ──────────────────────────────────
    r4a, r4b = st.columns(2)
    with r4a:
        pm_card("อุปกรณ์ใช้ไฟสูง (ปั๊ม/มอเตอร์)", "heavy", 0, 20, kp="heavy")
    with r4b:
        pm_card("จำนวนรถยนต์ไฟฟ้า (EV)", "ev", 0, 10, kp="ev")

    # ── แถว 5: ระบบเฟส ─────────────────────────────────────────
    phase_opts = ["1 เฟส (Single Phase)", "3 เฟส (Three Phase)"]
    ph_short   = {"1 เฟส (Single Phase)": "1 เฟส", "3 เฟส (Three Phase)": "3 เฟส"}
    ph_icon    = "🔌" if "1" in st.session_state.phase else "⚡"
    ph_display = ph_short.get(st.session_state.phase, st.session_state.phase)
    st.markdown(f'''<div class="icard">
        <div class="icard-label">ระบบไฟฟ้าในบ้าน (เฟส)</div>
        <div class="icard-val" style="font-size:26px;">{ph_icon} {ph_display}</div>
    </div>''', unsafe_allow_html=True)
    chosen = st.radio("", phase_opts,
        index=phase_opts.index(st.session_state.phase) if st.session_state.phase in phase_opts else 0,
        horizontal=True, label_visibility="collapsed", key="phase_radio")
    if chosen != st.session_state.phase:
        st.session_state.phase = chosen; st.rerun()

    # ── แถว 6: ขนาดพื้นที่หลังคา ──────────────────────────────
    wv, lv = st.session_state.w, st.session_state.l
    st.markdown(f'''<div class="icard">
        <div class="icard-label">ขนาดพื้นที่หลังคา (กว้าง × ยาว)</div>
        <div class="icard-val">{wv}<span style="font-size:16px;color:#bbb"> × </span>{lv}<span style="font-size:13px;color:#bbb"> ม.</span></div>
    </div>''', unsafe_allow_html=True)
    # W row — ➖ ซ้าย | label กลาง | ➕ ขวา
    wc1, wc2, wc3 = st.columns([1, 25, 1])
    with wc1:
        if st.button("W−", key="wm"): upd('w', -1, 0, 50); st.rerun()
    with wc2:
        st.markdown(f'<div style="text-align:center;font-size:13px;color:#666;padding-top:10px;font-weight:600;">กว้าง {wv} ม.</div>', unsafe_allow_html=True)
    with wc3:
        if st.button("W+", key="wp"): upd('w', 1, 0, 50); st.rerun()
    # L row — ➖ ซ้าย | label กลาง | ➕ ขวา
    lc1, lc2, lc3 = st.columns([1, 25, 1])
    with lc1:
        if st.button("L−", key="lm"): upd('l', -1, 0, 100); st.rerun()
    with lc2:
        st.markdown(f'<div style="text-align:center;font-size:13px;color:#666;padding-top:10px;font-weight:600;">ยาว {lv} ม.</div>', unsafe_allow_html=True)
    with lc3:
        if st.button("L+", key="lp"): upd('l', 1, 0, 100); st.rerun()

    # ── ปุ่มท้ายหน้า ───────────────────────────────────────────
    st.write("")
    st.markdown('<div class="main-btn">', unsafe_allow_html=True)
    if st.button("📊 คำนวณและวิเคราะห์การติดตั้ง", use_container_width=True, key="calc_btn"):
        go('result')
    st.markdown('</div>', unsafe_allow_html=True)

    st.write("")
    st.markdown('<div class="main-btn">', unsafe_allow_html=True)
    if st.button("💬 คำถามที่พบบ่อย (FAQ)", use_container_width=True, key="faq_btn"):
        go('faq')
    st.markdown('</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# หน้า 2 : ผลลัพธ์
# ─────────────────────────────────────────────────────────────
elif st.session_state.page == 'result':

    kwp = max((st.session_state.bill / 1150) * (st.session_state.ratio / 100)
              + (st.session_state.air * 0.45), 0.5)

    is_3phase = "3 เฟส" in st.session_state.get('phase', '1 เฟส')
    if is_3phase:
        kwp = max(kwp, 3.0)
        inverter_note = "อินเวอร์เตอร์ 3 เฟส (Three Phase Inverter)"
        phase_label   = "3 เฟส ⚡"
    else:
        inverter_note = "อินเวอร์เตอร์ 1 เฟส (Single Phase Inverter)"
        phase_label   = "1 เฟส 🔌"

    panels      = int(np.ceil(kwp * 1000 / 550))
    area_needed = kwp * 8
    area_user   = st.session_state.w * st.session_state.l
    area_ok     = area_user >= area_needed

    monthly_kwh  = kwp * 4.5 * 30
    self_r       = st.session_state.ratio / 100
    monthly_save = monthly_kwh * self_r        * 4.20
    monthly_sell = monthly_kwh * (1 - self_r) * 2.20
    monthly_tot  = monthly_save + monthly_sell
    yearly_tot   = monthly_tot * 12

    install_cost  = kwp * 32000
    payback_years = (install_cost / yearly_tot) if yearly_tot > 0 else 99.0
    total_gain    = yearly_tot * 25 - install_cost

    st.markdown(f'''<div class="hero-box">
        <div style="font-size:13px;opacity:.6;margin-bottom:4px;">ขนาดระบบที่แนะนำสำหรับบ้านของคุณ</div>
        <div style="font-size:48px;font-weight:700;color:#FFD166;line-height:1.1;">{kwp:.2f} kWp</div>
        <div style="font-size:14px;opacity:.8;margin-top:6px;">
            {panels} แผง (550W) &nbsp;·&nbsp;
            พื้นที่ต้องการ {area_needed:.0f} ตร.ม. &nbsp;·&nbsp;
            พื้นที่ของคุณ {area_user} ตร.ม. {'✅' if area_ok else '⚠️'}
        </div>
        <div style="font-size:13px;opacity:.7;margin-top:8px;background:rgba(255,255,255,0.1);
                    border-radius:8px;padding:6px 12px;display:inline-block;">
            ระบบ {phase_label} &nbsp;·&nbsp; {inverter_note}
        </div>
    </div>''', unsafe_allow_html=True)

    # แถว 1a: ผลิตไฟ + ประหยัด
    c1, c2 = st.columns(2)
    for col, lbl, val, unit, color in zip(
        [c1, c2],
        ["⚡ ผลิตไฟได้/เดือน", "💰 ประหยัดค่าไฟ/เดือน"],
        [f"{monthly_kwh:.0f}", f"{monthly_save:,.0f}"],
        ["หน่วย (kWh)", "บาท"],
        ["#0ea5e9", "#22c55e"]
    ):
        with col:
            st.markdown(f'''<div class="rcard">
                <div class="rcard-label">{lbl}</div>
                <div class="rcard-val" style="color:{color};">{val}</div>
                <div class="rcard-unit">{unit}</div>
            </div>''', unsafe_allow_html=True)

    # แถว 1b: ขายไฟ + รายปี
    c3, c4 = st.columns(2)
    for col, lbl, val, unit, color in zip(
        [c3, c4],
        ["📤 รายได้ขายไฟ/เดือน", "📅 รวมผลประโยชน์/ปี"],
        [f"{monthly_sell:,.0f}", f"{yearly_tot:,.0f}"],
        ["บาท", "บาท/ปี"],
        ["#8b5cf6", "#f59e0b"]
    ):
        with col:
            st.markdown(f'''<div class="rcard">
                <div class="rcard-label">{lbl}</div>
                <div class="rcard-val" style="color:{color};">{val}</div>
                <div class="rcard-unit">{unit}</div>
            </div>''', unsafe_allow_html=True)

    st.write("")
    p1, p2, p3 = st.columns(3)
    pb_color = "#22c55e" if payback_years <= 7 else "#f59e0b" if payback_years <= 12 else "#ef4444"

    with p1:
        st.markdown(f'''<div class="rcard">
            <div class="rcard-label">🏗️ เงินลงทุนติดตั้ง (ประมาณ)</div>
            <div class="rcard-val" style="font-size:26px;">{install_cost:,.0f}</div>
            <div class="rcard-unit">บาท (~{install_cost/kwp:,.0f} บาท/kWp)</div>
        </div>''', unsafe_allow_html=True)
    with p2:
        st.markdown(f'''<div class="rcard">
            <div class="rcard-label">⏱️ ระยะเวลาคืนทุน</div>
            <div class="rcard-val" style="color:{pb_color};font-size:36px;">{payback_years:.1f}</div>
            <div class="rcard-unit">ปี</div>
        </div>''', unsafe_allow_html=True)
    with p3:
        gc = "#22c55e" if total_gain > 0 else "#ef4444"
        st.markdown(f'''<div class="rcard">
            <div class="rcard-label">📈 กำไรสุทธิตลอด 25 ปี</div>
            <div class="rcard-val" style="color:{gc};font-size:26px;">{total_gain:,.0f}</div>
            <div class="rcard-unit">บาท</div>
        </div>''', unsafe_allow_html=True)

    st.write("")
    pct = min(payback_years / 25 * 100, 100)
    marks = "".join([
        f'<span style="position:absolute;left:{m/25*100:.0f}%;transform:translateX(-50%);font-size:10px;color:#bbb;">{m}</span>'
        for m in [5, 10, 15, 20, 25]
    ])
    verdict = ('🟢 คืนทุนเร็ว — คุ้มค่ามาก' if payback_years <= 7
               else '🟡 คืนทุนปานกลาง — คุ้มค่าดี' if payback_years <= 12
               else '🔴 คืนทุนช้า — ควรปรึกษาผู้เชี่ยวชาญ')

    st.markdown(f'''<div class="pb-box">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">
            <span style="font-size:14px;font-weight:600;">📊 ระยะเวลาคืนทุน (เทียบกับอายุแผง 25 ปี)</span>
            <span style="font-size:15px;font-weight:700;color:{pb_color};">{payback_years:.1f} ปี</span>
        </div>
        <div style="position:relative;background:#f0f0f0;border-radius:8px;height:22px;overflow:hidden;border:1px solid #e0e0e0;">
            <div style="background:{pb_color};height:100%;width:{pct:.1f}%;border-radius:6px 0 0 6px;"></div>
        </div>
        <div style="position:relative;height:18px;margin-top:3px;">{marks}</div>
        <div style="text-align:center;margin-top:10px;font-size:13px;color:#555;font-weight:500;">{verdict}</div>
    </div>''', unsafe_allow_html=True)

    _, bb, _ = st.columns([1, 2, 1])
    with bb:
        st.markdown('<div class="main-btn">', unsafe_allow_html=True)
        if st.button("⬅️ กลับแก้ไขข้อมูล", use_container_width=True, key="back_btn"):
            go('home')
        st.markdown('</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# หน้า 3 : FAQ
# ─────────────────────────────────────────────────────────────
elif st.session_state.page == 'faq':

    st.markdown('<p class="page-title">💬 คำถามที่พบบ่อย</p>', unsafe_allow_html=True)

    faqs = [
        ("🔌", "ระบบ 1 เฟส vs 3 เฟส ต่างกันอย่างไร?",
         "บ้านทั่วไปใช้ไฟ 220V 1 เฟส — ติดโซล่าได้สูงสุด ~5 kWp\n"
         "บ้านใหญ่มิเตอร์ 3 เฟส (380V) — ติดได้ 10 kWp ขึ้นไป\n"
         "ดูจากมิเตอร์: 1 เฟส = 2 สาย, 3 เฟส = 4 สาย"),
        ("🏠", "บ้านเช่าหรือทาวน์โฮมติดได้ไหม?",
         "ติดได้ แต่ต้องได้รับอนุญาตจากเจ้าของบ้าน/นิติบุคคล และหลังคาต้องรับน้ำหนักแผงได้ (20–25 กก./แผง)"),
        ("📐", "ต้องใช้พื้นที่หลังคาเท่าไหร่?",
         "แผง 550W 1 แผง ใช้พื้นที่ ~2.6 ตร.ม. ระบบ 3 kWp ต้องการ ~16–20 ตร.ม."),
        ("⚡", "ถ้าไฟดับ โซล่าเซลล์ยังใช้งานได้ไหม?",
         "ระบบ On-grid จะหยุดพร้อมไฟหลวง หากต้องการไฟสำรองต้องเพิ่มแบตเตอรี่ (ระบบ Hybrid)"),
        ("☀️", "ติดโซล่าเซลล์แล้วขายไฟคืน PEA ได้ไหม?",
         "ได้เลย! PEA รับซื้อ 2.20 บาท/หน่วย นาน 10 ปี สมัครที่สำนักงาน PEA ในพื้นที่"),
        ("💡", "ควรเลือกยี่ห้อแผงและอินเวอร์เตอร์อะไร?",
         "แผง: LONGi, JA Solar, Canadian Solar (รับประกัน 25 ปี)\nอินเวอร์เตอร์: Huawei SUN2000, Fronius, SolarEdge"),
        ("🔋", "ระบบ On-grid vs Hybrid ต่างกันอย่างไร?",
         "On-grid: ขายไฟคืนได้ ไม่มีแบตฯ ราคาถูกกว่า\nHybrid: มีแบตสำรองไฟ ราคาสูงขึ้น 50–100%"),
        ("🧼", "ต้องดูแลรักษาแผงอย่างไร?",
         "ล้างปีละ 1–2 ครั้ง ตรวจสอบ App monitoring ถ้ากำลังผลิตลดลงผิดปกติให้แจ้งช่าง"),
        ("🏦", "ต้องลงทุนเท่าไหร่ และมีสินเชื่อไหม?",
         "~30,000–35,000 บาท/kWp บ้าน 3–5 kWp ใช้เงิน 100,000–175,000 บาท\nมีสินเชื่อโซล่าจากกรุงไทย ออมสิน KBank"),
        ("📋", "ขั้นตอนการติดตั้งมีอะไรบ้าง?",
         "1) สำรวจ/ออกแบบ → 2) ยื่นขออนุญาต PEA (~30–60 วัน) → 3) ติดตั้ง (1–2 วัน) → 4) PEA ตรวจ/ติดมิเตอร์ → 5) เปิดใช้งาน"),
        ("📊", "แผงโซล่าจะประสิทธิภาพลดลงไหมตามอายุ?",
         "ลดลง ~0.5–0.7%/ปี แผงมาตรฐาน IEC รับประกันประสิทธิภาพ ≥80% ที่ปีที่ 25"),
    ]

    for icon, q, a in faqs:
        with st.expander(f"{icon}  {q}"):
            st.markdown(a.replace('\n', '  \n'))

    st.write("")
    _, hb, _ = st.columns([1, 2, 1])
    with hb:
        st.markdown('<div class="main-btn">', unsafe_allow_html=True)
        if st.button("🏠 กลับหน้าหลัก", use_container_width=True, key="home_btn"):
            go('home')
        st.markdown('</div>', unsafe_allow_html=True)
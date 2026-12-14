"""SustainStyle — Interactive Mobile Prototype (FA-2)
GreenLab Innovations Pvt. Ltd. | Critical and Creative Thinking (IADAI203)
Author: Zene Sophie Anand (1000442 · 12AI)
"""

import streamlit as st

st.set_page_config(
    page_title="SustainStyle · Interactive Prototype (FA-2)",
    page_icon="🌿",
    layout="centered",
    initial_sidebar_state="expanded",
)

# -----------------------------------------------------------------------------
# Editorial Botanical Styling (Matches FA-1 Canva Whiteboard)
# -----------------------------------------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=JetBrains+Mono:wght@500;600&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --canvas: #F6F2EA;
    --card: #FFFCF7;
    --forest: #1C3B28;
    --forest-mid: #2C593D;
    --sage: #4B7458;
    --sage-soft: #E5EFE8;
    --ink: #1A211B;
    --muted: #5A645B;
    --red: #C0392B;
    --red-soft: #FDECEB;
    --amber: #C88214;
    --amber-soft: #FEF5E4;
    --green: #1E7A46;
    --green-soft: #E6F5EC;
    --border: rgba(26, 33, 27, 0.10);
}

html, body, .stApp {
    background-color: var(--canvas) !important;
    color: var(--ink) !important;
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif !important;
}

[data-testid="stHeader"] {
    background-color: var(--canvas) !important;
}

[data-testid="stSidebar"] {
    background-color: #EFE9DC !important;
    color: var(--ink) !important;
}

[data-testid="stSidebar"] * {
    color: var(--ink) !important;
}

label, label p, .stRadio label, .stRadio p, .stSelectbox label, .stSlider label, .stTextArea label,
[data-testid="stWidgetLabel"] p, [data-baseweb="radio"] div {
    color: var(--ink) !important;
}

[data-baseweb="select"] > div {
    background-color: #FFFCF7 !important;
    color: var(--ink) !important;
    border-color: rgba(28, 59, 40, 0.22) !important;
}

div.stButton > button[kind="secondary"] {
    background-color: #FFFCF7 !important;
    color: #1C3B28 !important;
    border: 1px solid rgba(28, 59, 40, 0.22) !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
}

div.stButton > button[kind="secondary"]:hover {
    background-color: #E5EFE8 !important;
    border-color: #1C3B28 !important;
}

div.stButton > button[kind="primary"] {
    background-color: #1C3B28 !important;
    color: #F7F5EE !important;
    border: 1px solid #1C3B28 !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
}

div.stButton > button[kind="primary"] p {
    color: #F7F5EE !important;
}

div.stButton > button[kind="secondary"] p {
    color: #1C3B28 !important;
}

#MainMenu, footer { visibility: hidden; }
.block-container { max-width: 760px !important; padding-top: 1.4rem !important; padding-bottom: 3rem !important; }

.ss-hero {
    background: linear-gradient(155deg, #173021 0%, #274E36 100%);
    color: #F7F5EE;
    border-radius: 20px;
    padding: 20px 24px;
    margin-bottom: 16px;
    box-shadow: 0 12px 26px -10px rgba(23, 48, 33, 0.35);
}
.ss-kicker {
    font-size: 0.72rem;
    font-weight: 800;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #9BE7B4;
    margin-bottom: 4px;
}
.ss-title {
    font-family: 'Fraunces', Georgia, serif !important;
    font-size: 1.85rem;
    font-weight: 700;
    line-height: 1.15;
    margin: 0 0 6px 0;
    color: #FFFFFF;
}
.ss-sub {
    font-size: 0.9rem;
    color: rgba(247, 245, 238, 0.86);
    margin: 0;
}

.ss-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 16px 18px;
    margin-bottom: 12px;
    box-shadow: 0 2px 10px rgba(26, 33, 27, 0.04);
}
.ss-stat-val {
    font-family: 'Fraunces', Georgia, serif !important;
    font-size: 1.45rem;
    font-weight: 700;
    color: var(--forest);
    line-height: 1.1;
}
.ss-stat-lbl {
    font-size: 0.75rem;
    font-weight: 700;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 0.05em;
    margin-bottom: 4px;
}
.ss-tip {
    background: #EFE9DC;
    border-left: 4px solid var(--forest);
    border-radius: 10px;
    padding: 11px 14px;
    font-size: 0.88rem;
    color: #2B332C;
    margin: 8px 0 14px 0;
}

.traffic-pill {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 6px 12px;
    border-radius: 999px;
    font-size: 0.82rem;
    font-weight: 800;
}
.tp-red { background: var(--red-soft); color: var(--red); }
.tp-yellow { background: var(--amber-soft); color: var(--amber); }
.tp-green { background: var(--green-soft); color: var(--green); }

.metric-bar-wrap { margin-bottom: 11px; }
.metric-bar-top {
    display: flex;
    justify-content: space-between;
    font-size: 0.84rem;
    font-weight: 700;
    margin-bottom: 4px;
}
.metric-track {
    height: 8px;
    background: #EAE5D9;
    border-radius: 999px;
    overflow: hidden;
}
.metric-fill { height: 100%; border-radius: 999px; }

.scanner-box {
    background: linear-gradient(160deg, #173021 0%, #234731 100%);
    color: #F7F5EE;
    border-radius: 18px;
    padding: 18px;
    text-align: center;
    margin-bottom: 12px;
}
.scanner-reticle {
    border: 1.5px dashed rgba(155, 231, 180, 0.55);
    background: rgba(10, 20, 14, 0.45);
    border-radius: 12px;
    padding: 18px 14px;
    margin-bottom: 10px;
}
.mono-code {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.78rem;
    letter-spacing: 0.14em;
    color: #9BE7B4;
}

div.stButton > button {
    border-radius: 12px !important;
    font-weight: 700 !important;
    border: 1px solid rgba(28, 59, 40, 0.18) !important;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# Garment & Alternatives Data (Aligned to FA-1 Canva Whiteboard)
# -----------------------------------------------------------------------------
GARMENTS = {
    "poly_knit": {
        "name": "Ribbed Polyester Knit",
        "brand": "Fast-Fashion Retail · #890412004512",
        "price": 1490,
        "score": 34,
        "tier": "red",
        "tier_label": "High Impact · Harmful (Red)",
        "summary": "85% virgin polyester & 15% acrylic blend with high microplastic shedding and unverified dye-house wastewater.",
        "care_ocr": "85% VIRGIN POLYESTER, 15% ACRYLIC · MACHINE WASH COLD · MADE IN TIER-3 FACILITY",
        "metrics": [
            ("Materials & Fibers", "85% Virgin Polyester / 15% Acrylic", 22, "#C0392B"),
            ("Carbon Footprint", "13.9 kg CO2e per garment", 28, "#C0392B"),
            ("Water Usage", "2,400 Liters (synthetic dye wash)", 40, "#C88214"),
            ("Ethical Labor", "Unverified Supply Chain", 46, "#C88214"),
        ],
        "alternatives": [
            {
                "id": "alt_merino",
                "title": "Vintage Merino Ribbed Knit",
                "category": "Pre-Loved Match",
                "price": "₹1,250",
                "score": 94,
                "pts": 20,
                "co2": "-88% CO2e",
                "water": "-2,400 L water",
                "note": "Verified secondhand match · zero virgin manufacturing emissions.",
            },
            {
                "id": "alt_fisherman",
                "title": "Organic Cotton Fisherman Knit",
                "category": "Certified Ethical",
                "price": "₹1,980",
                "score": 88,
                "pts": 20,
                "co2": "-71% CO2e",
                "water": "-1,750 L water",
                "note": "GOTS-certified organic cotton with Fair Trade living-wage audit.",
            },
            {
                "id": "alt_rental",
                "title": "Weekend Capsule Knit Rental",
                "category": "Local Rental",
                "price": "₹450 / week",
                "score": 91,
                "pts": 25,
                "co2": "-82% CO2e",
                "water": "-2,100 L water",
                "note": "Circular local wardrobe share — cuts idle closet waste.",
            },
        ],
    },
    "blend_hoodie": {
        "name": "Cotton-Poly Everyday Hoodie",
        "brand": "Mainstream Streetwear · #890412006120",
        "price": 1899,
        "score": 58,
        "tier": "yellow",
        "tier_label": "Moderate Impact (Yellow)",
        "summary": "60% conventional cotton / 40% polyester fleece. Durable mid-weight knit, but uses non-organic cotton water footprint.",
        "care_ocr": "60% CONVENTIONAL COTTON, 40% POLYESTER · TUMBLE DRY LOW",
        "metrics": [
            ("Materials & Fibers", "60% Cotton / 40% Polyester", 54, "#C88214"),
            ("Carbon Footprint", "7.8 kg CO2e per garment", 60, "#C88214"),
            ("Water Usage", "1,650 Liters", 50, "#C88214"),
            ("Ethical Labor", "Partial Tier-1 Audit", 68, "#1E7A46"),
        ],
        "alternatives": [
            {
                "id": "alt_recycled_hoodie",
                "title": "100% Recycled Cotton Loopback Hoodie",
                "category": "Certified Ethical",
                "price": "₹1,950",
                "score": 89,
                "pts": 20,
                "co2": "-62% CO2e",
                "water": "-1,420 L water",
                "note": "GRS-certified post-industrial cotton scraps; zero virgin dye.",
            },
            {
                "id": "alt_thrift_hoodie",
                "title": "Pre-Loved Heavyweight Pullover",
                "category": "Pre-Loved Match",
                "price": "₹890",
                "score": 95,
                "pts": 25,
                "co2": "-91% CO2e",
                "water": "-1,650 L water",
                "note": "Authenticated circular thrift match in identical boxy fit.",
            },
        ],
    },
    "denim_jacket": {
        "name": "Recycled Denim Jacket",
        "brand": "ReWeave Circular · #890412007893",
        "price": 2650,
        "score": 82,
        "tier": "green",
        "tier_label": "Low Impact · Eco-Friendly (Green)",
        "summary": "80% post-consumer recycled denim & 20% organic cotton with ozone-wash finishing (80% less water).",
        "care_ocr": "80% RECYCLED DENIM COTTON, 20% GOTS ORGANIC COTTON · LINE DRY",
        "metrics": [
            ("Materials & Fibers", "80% Recycled / 20% Organic", 86, "#1E7A46"),
            ("Carbon Footprint", "4.1 kg CO2e per garment", 80, "#1E7A46"),
            ("Water Usage", "480 Liters (Ozone Finish)", 84, "#1E7A46"),
            ("Ethical Labor", "SA8000 Certified Factory", 78, "#1E7A46"),
        ],
        "alternatives": [
            {
                "id": "alt_denim_rent",
                "title": "Vintage Selvedge Denim Share",
                "category": "Local Rental",
                "price": "₹500 / week",
                "score": 93,
                "pts": 25,
                "co2": "-78% CO2e",
                "water": "-480 L water",
                "note": "Community closet rental for occasional outerwear layering.",
            },
            {
                "id": "alt_hemp_jacket",
                "title": "Undyed Hemp Chore Jacket",
                "category": "Certified Ethical",
                "price": "₹2,800",
                "score": 92,
                "pts": 20,
                "co2": "-35% CO2e",
                "water": "-220 L water",
                "note": "Rain-fed Himalayan hemp with natural corozo nut buttons.",
            },
        ],
    },
    "linen_skirt": {
        "name": "Organic Linen Skirt",
        "brand": "EarthLoom Studio · #890412009104",
        "price": 1850,
        "score": 89,
        "tier": "green",
        "tier_label": "Low Impact · Eco-Friendly (Green)",
        "summary": "100% European flax linen dyed with plant-based indigo; biodegradable fibers and Fair Trade certified stitching.",
        "care_ocr": "100% GOTS ORGANIC FLAX LINEN · NATURAL BOTANICAL DYE",
        "metrics": [
            ("Materials & Fibers", "100% GOTS Organic Flax Linen", 94, "#1E7A46"),
            ("Carbon Footprint", "2.6 kg CO2e per garment", 88, "#1E7A46"),
            ("Water Usage", "310 Liters (Rain-Fed Flax)", 91, "#1E7A46"),
            ("Ethical Labor", "Fair Trade Living Wage", 84, "#1E7A46"),
        ],
        "alternatives": [
            {
                "id": "alt_linen_swap",
                "title": "Pre-Loved Midi Flax Skirt",
                "category": "Pre-Loved Match",
                "price": "₹920",
                "score": 96,
                "pts": 25,
                "co2": "-89% CO2e",
                "water": "-310 L water",
                "note": "Circular wardrobe match from verified local seller.",
            },
        ],
    },
}

REWARDS = [
    ("rew_tailor", "🪡 ₹200 Local Tailor & Repair Voucher", "Extend garment life instead of buying new", 400, "SUSTAIN-MEND-200"),
    ("rew_thrift", "🏷️ 15% Off Verified Thrift Store Credit", "Valid on partner pre-loved & circular shops", 350, "THRIFT-15-ZENE"),
    ("rew_mangrove", "🌱 Plant 2 Mangroves", "Verified coastal restoration contribution", 250, "MANGROVE-2X-2026"),
]

REWARD_BADGES = [
    ("first_scan", "📸", "First Scan", "Scan your first clothing barcode or care label"),
    ("eco_80", "🌿", "Eco-Shopper 80+", "Scan or inspect an item scoring 80+ / 100"),
    ("swapper", "♻️", "Circular Swapper", "Choose a pre-loved, ethical, or rental match"),
    ("rewear", "👕", "Re-Wear Pioneer", "Log a re-wear, repair, or wardrobe wear action"),
    ("sharer", "📤", "Impact Sharer", "Share a Fashion Nutrition Label score"),
    ("champ_500", "🏆", "Eco-Champion 500+", "Reach 500 or more GreenPoints"),
]

# -----------------------------------------------------------------------------
# Session State Initialization (Matches Canva Home Baseline: 420 pts, 10,600L, 31.8kg)
# -----------------------------------------------------------------------------
if "screen" not in st.session_state:
    st.session_state.screen = "Home"
if "active_item" not in st.session_state:
    st.session_state.active_item = "poly_knit"
if "points" not in st.session_state:
    st.session_state.points = 420
if "water_saved" not in st.session_state:
    st.session_state.water_saved = 10600
if "co2_saved" not in st.session_state:
    st.session_state.co2_saved = 31.8
if "chosen_alts" not in st.session_state:
    st.session_state.chosen_alts = set()
if "redeemed" not in st.session_state:
    st.session_state.redeemed = {}
if "scans_count" not in st.session_state:
    st.session_state.scans_count = 0
if "high_score_scanned" not in st.session_state:
    st.session_state.high_score_scanned = False
if "circular_actions" not in st.session_state:
    st.session_state.circular_actions = 0
if "shared_count" not in st.session_state:
    st.session_state.shared_count = 0
if "unlocked_badges" not in st.session_state:
    st.session_state.unlocked_badges = set()
if "newly_unlocked" not in st.session_state:
    st.session_state.newly_unlocked = []
if "actions" not in st.session_state:
    st.session_state.actions = [
        ("Scanned Organic Linen Skirt (89/100)", "+10 pts"),
        ("Swapped to Vintage Merino Knit", "+20 pts"),
        ("Re-wore Recycled Denim Jacket (5x)", "+15 pts"),
    ]
if "wardrobe" not in st.session_state:
    st.session_state.wardrobe = [
        {"item": "Organic Linen Skirt", "score": 89, "wears": 14, "status": "Eco Verified"},
        {"item": "Recycled Denim Jacket", "score": 82, "wears": 22, "status": "Eco Verified"},
        {"item": "Ribbed Polyester Knit", "score": 34, "wears": 3, "status": "Swap Suggested"},
    ]

def evaluate_badges():
    """Automatically unlock reward badges when score or action milestones are met."""
    conditions = {
        "first_scan": st.session_state.scans_count >= 1,
        "eco_80": st.session_state.high_score_scanned,
        "swapper": len(st.session_state.chosen_alts) >= 1,
        "rewear": st.session_state.circular_actions >= 1,
        "sharer": st.session_state.shared_count >= 1,
        "champ_500": st.session_state.points >= 500,
    }
    freshly_earned = []
    for bid, icon, title, _ in REWARD_BADGES:
        if conditions.get(bid) and bid not in st.session_state.unlocked_badges:
            st.session_state.unlocked_badges.add(bid)
            freshly_earned.append(f"{icon} {title}")
    if freshly_earned:
        st.session_state.newly_unlocked = freshly_earned
        for badge_label in freshly_earned:
            st.session_state.actions.insert(0, (f"Badge Unlocked: {badge_label}", "Badge"))

def add_points(pts: int, label: str):
    st.session_state.points += pts
    st.session_state.actions.insert(0, (label, f"+{pts} pts"))
    evaluate_badges()

def navigate(target: str, item_key: str | None = None):
    if item_key:
        st.session_state.active_item = item_key
        if GARMENTS[item_key]["score"] >= 80:
            st.session_state.high_score_scanned = True
            evaluate_badges()
    st.session_state.screen = target

# -----------------------------------------------------------------------------
# Sidebar Context (Student Info + Quick Demo Controls)
# -----------------------------------------------------------------------------
with st.sidebar:
    st.markdown("### 🌿 SustainStyle FA-2")
    st.caption("**GreenLab Innovations Pvt. Ltd.**\nZene Sophie Anand · `1000442` · `12AI`\nCourse: `IADAI203`")
    st.divider()
    st.markdown("**Live Impact Wallet**")
    st.metric("GreenPoints", f"{st.session_state.points:,} pts", "Level 3 · Circular Stylist")
    st.metric("Reward Badges", f"{len(st.session_state.unlocked_badges)} / {len(REWARD_BADGES)} unlocked")
    st.metric("Water Saved", f"{st.session_state.water_saved:,} L")
    st.metric("CO2 Avoided", f"{st.session_state.co2_saved:.1f} kg")
    st.divider()
    st.markdown("**Quick Garment Jump**")
    for k, g in GARMENTS.items():
        dot = {"red": "🔴", "yellow": "🟡", "green": "🟢"}[g["tier"]]
        if st.button(f"{dot} {g['name']} ({g['score']})", key=f"sb_{k}", use_container_width=True):
            navigate("Eco-Score", k)
            st.rerun()

# -----------------------------------------------------------------------------
# Top Hero Banner & Persistent Navigation Bar
# -----------------------------------------------------------------------------
st.markdown(f"""
<div class="ss-hero">
  <div class="ss-kicker">GreenLab Innovations · SustainStyle Mobile Prototype (FA-2)</div>
  <h1 class="ss-title">Good style. Better planet.</h1>
  <p class="ss-sub">Scan tags, inspect Fashion Nutrition Labels, discover pre-loved &amp; ethical swaps, and earn GreenPoints ({st.session_state.points:,} pts).</p>
</div>
""", unsafe_allow_html=True)

NAV_TABS = ["Home", "Scan", "Eco-Score", "Swap", "Points", "Wardrobe"]
nav_cols = st.columns(len(NAV_TABS))
ICONS = {"Home": "🏠", "Scan": "📷", "Eco-Score": "🚦", "Swap": "♻️", "Points": "🌿", "Wardrobe": "🧥"}
for col, tab in zip(nav_cols, NAV_TABS):
    is_active = st.session_state.screen == tab
    label = f"{ICONS[tab]} {tab}"
    if col.button(label, key=f"nav_{tab}", type="primary" if is_active else "secondary", use_container_width=True):
        navigate(tab)
        st.rerun()

st.write("")

if st.session_state.newly_unlocked:
    earned_txt = " · ".join(st.session_state.newly_unlocked)
    st.success(f"🎉 New Reward Badge Unlocked: **{earned_txt}** — View all badges in the **Points** tab!")
    st.session_state.newly_unlocked = []

# -----------------------------------------------------------------------------
# SCREEN 1: HOME DASHBOARD
# -----------------------------------------------------------------------------
if st.session_state.screen == "Home":
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(f'<div class="ss-card"><div class="ss-stat-lbl">Water Saved</div><div class="ss-stat-val">{st.session_state.water_saved:,} L</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="ss-card"><div class="ss-stat-lbl">CO2 Avoided</div><div class="ss-stat-val">{st.session_state.co2_saved:.1f} kg</div></div>', unsafe_allow_html=True)
    with c3:
        st.markdown(f'<div class="ss-card"><div class="ss-stat-lbl">GreenPoints</div><div class="ss-stat-val">{st.session_state.points:,} pts</div></div>', unsafe_allow_html=True)
    with c4:
        st.markdown(f'<div class="ss-card"><div class="ss-stat-lbl">Reward Badges</div><div class="ss-stat-val">{len(st.session_state.unlocked_badges)} / {len(REWARD_BADGES)}</div></div>', unsafe_allow_html=True)

    st.markdown('<div class="ss-tip"><strong>Daily Impact Tip:</strong> One conventional cotton tee requires <strong>2,700 litres of water</strong>. Fast fashion produces 92M tonnes of textile waste/year (&lt;1% recycled).</div>', unsafe_allow_html=True)

    if st.button("📷 Scan a Clothing Barcode or Care Label Now", type="primary", use_container_width=True):
        navigate("Scan")
        st.rerun()

    st.markdown("#### Recent Garment Scans")
    for key in ["linen_skirt", "poly_knit", "denim_jacket", "blend_hoodie"]:
        item = GARMENTS[key]
        pill_cls = f"tp-{item['tier']}"
        col_a, col_b = st.columns([3.2, 1.3])
        with col_a:
            st.markdown(f"""
            <div class="ss-card" style="margin-bottom:8px; padding:12px 15px;">
              <div style="display:flex; justify-content:space-between; align-items:center;">
                <div>
                  <div style="font-weight:800; font-size:0.95rem;">{item['name']}</div>
                  <div style="font-size:0.8rem; color:#5A645B;">{item['brand']}</div>
                </div>
                <span class="traffic-pill {pill_cls}">{item['score']}/100</span>
              </div>
            </div>
            """, unsafe_allow_html=True)
        with col_b:
            st.write("")
            if st.button("View Score →", key=f"home_open_{key}", use_container_width=True):
                navigate("Eco-Score", key)
                st.rerun()

# -----------------------------------------------------------------------------
# SCREEN 2: HYBRID BARCODE + CARE-LABEL OCR SCANNER
# -----------------------------------------------------------------------------
elif st.session_state.screen == "Scan":
    st.markdown("### Meet your next piece.")
    st.caption("Morphological Chart MVP: Hybrid Barcode + Care-Label OCR Scanner (1-tap guest scan, no login required).")

    scan_mode = st.radio("Select Scan Input Mode", ["Barcode Scan", "Fabric Tag OCR"], horizontal=True)

    if scan_mode == "Barcode Scan":
        st.markdown("""
        <div class="scanner-box">
          <div class="scanner-reticle">
            <div style="font-size:1.8rem; letter-spacing:2px;">||| || |||| ||| ||</div>
            <div class="mono-code">ALIGN HANGTAG BARCODE · READY</div>
          </div>
          <div style="font-size:0.84rem; opacity:0.88;">Select a sample garment hangtag below to simulate scanning (+10 GreenPoints)</div>
        </div>
        """, unsafe_allow_html=True)

        sample_choice = st.selectbox(
            "Sample Hangtag Barcode",
            options=list(GARMENTS.keys()),
            format_func=lambda k: f"{GARMENTS[k]['name']} — Score {GARMENTS[k]['score']}/100 ({GARMENTS[k]['tier'].upper()})",
            index=list(GARMENTS.keys()).index(st.session_state.active_item),
        )
        if st.button("🔍 Try Sample Barcode & Generate Eco-Score (+10 pts)", type="primary", use_container_width=True):
            st.session_state.scans_count += 1
            if GARMENTS[sample_choice]["score"] >= 80:
                st.session_state.high_score_scanned = True
            add_points(10, f"Barcode scanned: {GARMENTS[sample_choice]['name']}")
            navigate("Eco-Score", sample_choice)
            st.rerun()

    else:
        st.markdown("""
        <div class="scanner-box">
          <div class="scanner-reticle">
            <div style="font-size:0.95rem; font-weight:700;">CARE-LABEL OCR ACTIVE</div>
            <div class="mono-code" style="margin-top:6px;">DETECTING FIBER % &amp; DYE CERTIFICATION</div>
          </div>
          <div style="font-size:0.84rem; opacity:0.88;">Inspect extracted care-label text or paste custom fiber composition</div>
        </div>
        """, unsafe_allow_html=True)

        preset_ocr = st.selectbox(
            "Load Sample Care Label",
            options=list(GARMENTS.keys()),
            format_func=lambda k: f"{GARMENTS[k]['name']}: {GARMENTS[k]['care_ocr'][:52]}...",
        )
        ocr_text = st.text_area("Extracted Care-Label Text", value=GARMENTS[preset_ocr]["care_ocr"], height=80)
        if st.button("🧾 Analyze Care-Label Fibers (+10 pts)", type="primary", use_container_width=True):
            txt = ocr_text.lower()
            if "hemp" in txt or "linen" in txt or "organic" in txt or "recycled" in txt:
                detected = "linen_skirt" if "linen" in txt else "denim_jacket"
            elif "polyester" in txt and "cotton" in txt:
                detected = "blend_hoodie"
            else:
                detected = "poly_knit"
            st.session_state.scans_count += 1
            if GARMENTS[detected]["score"] >= 80:
                st.session_state.high_score_scanned = True
            add_points(10, f"Care-label OCR: {GARMENTS[detected]['name']}")
            navigate("Eco-Score", detected)
            st.rerun()

# -----------------------------------------------------------------------------
# SCREEN 3: ECO-SCORE RESULT ("FASHION NUTRITION LABEL")
# -----------------------------------------------------------------------------
elif st.session_state.screen == "Eco-Score":
    item = GARMENTS[st.session_state.active_item]
    tp_cls = f"tp-{item['tier']}"
    dots = {
        "red": "🔴 ⚪ ⚪",
        "yellow": "⚪ 🟡 ⚪",
        "green": "⚪ ⚪ 🟢",
    }[item["tier"]]

    col_top1, col_top2 = st.columns([1, 1])
    with col_top1:
        if st.button("← Scan Another Item"):
            navigate("Scan")
            st.rerun()
    with col_top2:
        if st.button("📤 Share Eco Impact (+15 pts)", use_container_width=True):
            st.session_state.shared_count += 1
            add_points(15, f"Shared Eco-Score for {item['name']}")
            st.rerun()

    st.markdown(f"""
    <div class="ss-card">
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:10px;">
        <span class="traffic-pill {tp_cls}">{dots} &nbsp; {item['tier_label']}</span>
        <span style="font-size:0.78rem; font-weight:700; color:#4B7458;">FASHION NUTRITION LABEL</span>
      </div>
      <div style="display:flex; align-items:center; gap:18px;">
        <div style="min-width:86px; text-align:center; background:#F6F2EA; border-radius:14px; padding:12px 10px;">
          <div style="font-family:'Fraunces',serif; font-size:2rem; font-weight:700; line-height:1;">{item['score']}</div>
          <div style="font-size:0.75rem; font-weight:700; color:#5A645B;">/ 100</div>
        </div>
        <div>
          <div style="font-size:0.74rem; font-weight:700; color:#4B7458; text-transform:uppercase;">{item['brand']}</div>
          <div style="font-size:1.18rem; font-weight:800; margin:2px 0 4px 0;">{item['name']}</div>
          <div style="font-size:0.86rem; color:#4A554B;">{item['summary']}</div>
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    # 4-Metric Split (flat HTML without indentation so CommonMark never renders a code block)
    bars_parts = ['<div class="ss-card"><div style="font-weight:800;font-size:0.95rem;margin-bottom:10px;">4-Metric Eco-Impact Breakdown</div>']
    for label, detail, pct, color in item["metrics"]:
        bars_parts.append(
            f'<div class="metric-bar-wrap">'
            f'<div class="metric-bar-top"><span>{label}</span>'
            f'<span style="color:#4A554B;font-weight:600;">{detail} ({pct}/100)</span></div>'
            f'<div class="metric-track"><div class="metric-fill" style="width:{pct}%;background:{color};"></div></div>'
            f'</div>'
        )
    bars_parts.append("</div>")
    st.markdown("".join(bars_parts), unsafe_allow_html=True)

    # SCAMPER Modify: Cost-Per-Wear Calculator
    with st.expander("🧮 Cost-Per-Wear & Longevity Calculator (SCAMPER Modify)", expanded=True):
        wears = st.slider("Expected number of wears", min_value=3, max_value=80, value=12 if item["tier"] == "red" else 40, key="cpw_slider")
        cpw = item["price"] / wears
        st.write(f"**Retail Price:** ₹{item['price']:,}  |  **Cost-Per-Wear:** `₹{cpw:.0f} / wear` over {wears} wears")
        if item["tier"] == "red" and wears < 20:
            st.caption("Tip: Fast-fashion synthetics average ~7–12 wears before pilling. Switching to natural or pre-loved fibers lowers cost-per-wear and cuts CO2 by up to 88%.")

    if st.button(f"♻️ Find Your Greener Match ({len(item['alternatives'])} Options) →", type="primary", use_container_width=True):
        navigate("Swap")
        st.rerun()

# -----------------------------------------------------------------------------
# SCREEN 4: AI GREENER ALTERNATIVES & STYLE SWAP
# -----------------------------------------------------------------------------
elif st.session_state.screen == "Swap":
    item = GARMENTS[st.session_state.active_item]
    st.markdown("### Find your greener match.")
    st.caption(f"AI Visual & Style Matches for **{item['name']} ({item['score']}/100)**")

    cat_filter = st.radio(
        "Filter Recommendations",
        ["All Matches", "Pre-Loved Match", "Certified Ethical", "Local Rental"],
        horizontal=True,
    )

    alts = [a for a in item["alternatives"] if cat_filter == "All Matches" or a["category"] == cat_filter]
    if not alts:
        st.info("No matches in this filter for the current garment. Select 'All Matches' to view all suggestions.")

    for alt in alts:
        chosen = alt["id"] in st.session_state.chosen_alts
        st.markdown(f"""
        <div class="ss-card">
          <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:10px;">
            <div>
              <div style="font-size:0.74rem; font-weight:800; color:#4B7458; text-transform:uppercase; letter-spacing:0.06em;">{alt['category']}</div>
              <div style="font-size:1.05rem; font-weight:800; margin:2px 0;">{alt['title']}</div>
              <div style="font-size:0.84rem; color:#4A554B; margin-bottom:8px;">{alt['note']}</div>
            </div>
            <span class="traffic-pill tp-green">{alt['score']}/100</span>
          </div>
          <div style="display:flex; gap:10px; flex-wrap:wrap; font-size:0.8rem; font-weight:700; color:#1C3B28;">
            <span style="background:#EFE9DC; padding:4px 9px; border-radius:8px;">🌿 {alt['co2']}</span>
            <span style="background:#EFE9DC; padding:4px 9px; border-radius:8px;">💧 {alt['water']}</span>
            <span style="background:#EFE9DC; padding:4px 9px; border-radius:8px;">💳 {alt['price']}</span>
          </div>
        </div>
        """, unsafe_allow_html=True)

        btn_txt = f"✓ Chosen (+{alt['pts']} pts logged)" if chosen else f"Choose & Earn +{alt['pts']} GreenPoints"
        if st.button(btn_txt, key=f"choose_{alt['id']}", disabled=chosen, use_container_width=True):
            st.session_state.chosen_alts.add(alt["id"])
            st.session_state.water_saved += 1800
            st.session_state.co2_saved = round(st.session_state.co2_saved + 9.4, 1)
            add_points(alt["pts"], f"Chose {alt['title']} ({alt['category']})")
            st.rerun()

# -----------------------------------------------------------------------------
# SCREEN 5: GREENPOINTS DASHBOARD & REWARDS
# -----------------------------------------------------------------------------
elif st.session_state.screen == "Points":
    pts = st.session_state.points
    next_lvl = 600 if pts < 600 else 1000
    lvl_name = "Level 3 · Circular Stylist" if pts < 600 else "Level 4 · Eco-Champion"
    pct = min(100, int((pts / next_lvl) * 100))

    st.markdown(f"""
    <div class="ss-hero" style="margin-bottom:14px;">
      <div class="ss-kicker">{lvl_name}</div>
      <div class="ss-title" style="font-size:2.1rem;">{pts:,} GreenPoints</div>
      <p class="ss-sub">{max(0, next_lvl - pts)} pts away from next tier ({pct}% complete)</p>
    </div>
    """, unsafe_allow_html=True)
    st.progress(pct / 100)

    # SCAMPER Reverse: Reward NOT buying new
    st.markdown("#### Log Circular Actions (No New Purchase)")
    ca1, ca2 = st.columns(2)
    with ca1:
        if st.button("👕 Re-wore Existing Outfit (+15 pts)", use_container_width=True):
            st.session_state.co2_saved = round(st.session_state.co2_saved + 1.8, 1)
            st.session_state.circular_actions += 1
            add_points(15, "Re-wore an existing outfit instead of buying new")
            st.rerun()
    with ca2:
        if st.button("🪡 Repaired / Donated Item (+30 pts)", use_container_width=True):
            st.session_state.water_saved += 650
            st.session_state.circular_actions += 1
            add_points(30, "Repaired or donated a garment")
            st.rerun()

    # Reward Badges Section (Automatically unlocked by scores & eco-actions)
    unlocked_cnt = len(st.session_state.unlocked_badges)
    st.markdown(f"#### Reward Badges ({unlocked_cnt} / {len(REWARD_BADGES)} Unlocked)")
    st.caption("Badges automatically unlock as you scan items, achieve 80+ Eco-Scores, swap sustainably, or log circular actions.")
    for row_start in range(0, len(REWARD_BADGES), 2):
        b_cols = st.columns(2)
        for col, (bid, b_icon, b_title, b_desc) in zip(b_cols, REWARD_BADGES[row_start:row_start + 2]):
            is_unlocked = bid in st.session_state.unlocked_badges
            bg = "#E6F5EC" if is_unlocked else "#EFE9DC"
            border = "1px solid rgba(30,122,70,0.35)" if is_unlocked else "1px solid rgba(26,33,27,0.10)"
            status_badge = "<span style='background:#1E7A46;color:#FFFFFF;padding:2px 8px;border-radius:999px;font-size:0.72rem;font-weight:700;'>Unlocked ✓</span>" if is_unlocked else "<span style='background:#DDD6C5;color:#4A554B;padding:2px 8px;border-radius:999px;font-size:0.72rem;font-weight:700;'>Locked</span>"
            opacity = "1" if is_unlocked else "0.78"
            col.markdown(
                f'<div style="background:{bg};border:{border};border-radius:14px;padding:12px 14px;margin-bottom:10px;opacity:{opacity};">'
                f'<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:4px;">'
                f'<span style="font-size:1.15rem;font-weight:800;">{b_icon} {b_title}</span>{status_badge}'
                f'</div>'
                f'<div style="font-size:0.8rem;color:#3D473E;">{b_desc}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )

    st.markdown("#### Redeem Tiered Eco-Rewards")
    for rid, rtitle, rsub, rcost, rcode in REWARDS:
        c_left, c_right = st.columns([3, 1.2])
        with c_left:
            unlocked = st.session_state.redeemed.get(rid)
            extra = f"<br><span style='color:#1E7A46; font-weight:700;'>Voucher Unlocked: {unlocked}</span>" if unlocked else ""
            st.markdown(f"""
            <div class="ss-card" style="padding:12px 14px; margin-bottom:8px;">
              <div style="font-weight:800; font-size:0.93rem;">{rtitle}</div>
              <div style="font-size:0.8rem; color:#5A645B;">{rsub} · <strong>{rcost} pts</strong>{extra}</div>
            </div>
            """, unsafe_allow_html=True)
        with c_right:
            st.write("")
            if rid in st.session_state.redeemed:
                st.button("Redeemed ✓", key=f"btn_{rid}", disabled=True, use_container_width=True)
            else:
                if st.button(f"Redeem {rcost}", key=f"btn_{rid}", use_container_width=True):
                    if st.session_state.points >= rcost:
                        st.session_state.points -= rcost
                        st.session_state.redeemed[rid] = rcode
                        st.session_state.actions.insert(0, (f"Redeemed {rtitle}", f"-{rcost} pts"))
                        st.rerun()
                    else:
                        st.warning(f"Need {rcost - st.session_state.points} more GreenPoints.")

    st.markdown("#### Recent Circular Actions")
    feed_html = '<div class="ss-card">'
    for act, delta in st.session_state.actions[:6]:
        color = "#1E7A46" if delta.startswith("+") else "#A87C2E"
        feed_html += f'<div style="display:flex; justify-content:space-between; padding:7px 0; border-bottom:1px solid rgba(26,33,27,0.07); font-size:0.86rem;"><span>{act}</span><strong style="color:{color};">{delta}</strong></div>'
    feed_html += "</div>"
    st.markdown(feed_html, unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# SCREEN 6: DIGITAL WARDROBE AUDITOR (SCAMPER Put to Other Use)
# -----------------------------------------------------------------------------
elif st.session_state.screen == "Wardrobe":
    st.markdown("### Digital Wardrobe Auditor")
    st.caption("SCAMPER (Put to Other Use): Audit garments you already own, track wears, and earn GreenPoints for extending garment lifespan.")

    avg_score = sum(w["score"] for w in st.session_state.wardrobe) / len(st.session_state.wardrobe)
    st.markdown(f'<div class="ss-card"><div class="ss-stat-lbl">Wardrobe Eco Average</div><div class="ss-stat-val">{avg_score:.0f} / 100</div><div style="font-size:0.83rem; color:#5A645B;">{len(st.session_state.wardrobe)} audited garments tracked</div></div>', unsafe_allow_html=True)

    for idx, w in enumerate(st.session_state.wardrobe):
        wc1, wc2 = st.columns([3, 1.3])
        with wc1:
            st.markdown(f"""
            <div class="ss-card" style="padding:12px 14px; margin-bottom:8px;">
              <div style="font-weight:800;">{w['item']} <span style="color:#4B7458; font-size:0.82rem;">({w['score']}/100)</span></div>
              <div style="font-size:0.8rem; color:#5A645B;">Total Wears: <strong>{w['wears']}x</strong> · Status: {w['status']}</div>
            </div>
            """, unsafe_allow_html=True)
        with wc2:
            st.write("")
            if st.button("+1 Wear (+15 pts)", key=f"wear_{idx}", use_container_width=True):
                st.session_state.wardrobe[idx]["wears"] += 1
                st.session_state.circular_actions += 1
                add_points(15, f"Logged re-wear: {w['item']}")
                st.rerun()

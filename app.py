"""SustainStyle — Interactive Prototype (FA-2)
GreenLab Innovations Pvt. Ltd. | Critical and Creative Thinking (IADAI203)
Author: Zene Sophie Anand (1000442 · 12AI)
"""

from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="SustainStyle · Interactive Prototype (FA-2)",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -----------------------------------------------------------------------------
# Cohesive Canva + Coolors.co Botanical & Bright Colorway
# -----------------------------------------------------------------------------
COOLORS_PALETTE = [
    ("Deep Forest", "#1B4E39", "Primary Brand & CTAs"),
    ("Fresh Leaf", "#22A06B", "Eco-Friendly & Badges"),
    ("Muted Sage", "#DDE0BC", "Botanical Cards"),
    ("Warm Cream", "#F7F3E4", "Editorial Canvas"),
    ("Marigold Amber", "#FFB340", "Scanner & Highlights"),
    ("Sunbeam Yellow", "#FFDE59", "Points & Bright Pills"),
    ("Warm Peach", "#FFC368", "Tips & Warm Accents"),
    ("Terracotta Red", "#E04F3E", "High-Impact Alert"),
]
COOLORS_URL = "https://coolors.co/1b4e39-22a06b-dde0bc-f7f3e4-ffb340-ffde59-ffc368-e04f3e"

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=JetBrains+Mono:wght@500;600&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --canvas: #F7F3E4;
    --card: #FFFFFF;
    --sage: #DDE0BC;
    --forest: #1B4E39;
    --leaf: #22A06B;
    --amber-bright: #FFB340;
    --yellow-bright: #FFDE59;
    --peach-bright: #FFC368;
    --ink: #141C17;
    --muted: #4A574D;
    --red: #E04F3E;
    --red-soft: #FDECEB;
    --amber: #C97A00;
    --amber-soft: #FFF4D6;
    --green: #1B7A4B;
    --green-soft: #E3F6EC;
    --border: rgba(27, 78, 57, 0.13);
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
    background-color: #EEF0DC !important;
    color: var(--ink) !important;
    border-right: 1px solid rgba(27, 78, 57, 0.12);
}
[data-testid="stSidebar"] * { color: var(--ink) !important; }

label, label p, .stRadio label, .stRadio p, .stSelectbox label, .stSlider label, .stTextArea label,
[data-testid="stWidgetLabel"] p, [data-baseweb="radio"] div {
    color: var(--ink) !important;
}

[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: var(--ink) !important;
    border-color: rgba(27, 78, 57, 0.22) !important;
}

div.stButton > button[kind="secondary"] {
    background-color: #FFFFFF !important;
    color: #1B4E39 !important;
    border: 1px solid rgba(27, 78, 57, 0.22) !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
}
div.stButton > button[kind="secondary"]:hover {
    background-color: #DDE0BC !important;
    border-color: #1B4E39 !important;
}
div.stButton > button[kind="primary"] {
    background-color: #1B4E39 !important;
    color: #FFFFFF !important;
    border: 1px solid #1B4E39 !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
}
div.stButton > button[kind="primary"] p { color: #FFFFFF !important; }
div.stButton > button[kind="secondary"] p { color: #1B4E39 !important; }

#MainMenu, footer { visibility: hidden; }
.block-container { max-width: 980px !important; padding-top: 2.8rem !important; padding-bottom: 3rem !important; }

.top-nav-shell {
    background: #FFFFFF;
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 8px 12px;
    margin-bottom: 12px;
    box-shadow: 0 3px 12px rgba(27, 78, 57, 0.06);
}

.ss-hero {
    background: linear-gradient(135deg, #1B4E39 0%, #24684C 65%, #2D7B5A 100%);
    color: #FFFFFF;
    border-radius: 20px;
    padding: 20px 24px;
    margin-bottom: 16px;
    position: relative;
    overflow: hidden;
    box-shadow: 0 12px 26px -10px rgba(27, 78, 57, 0.35);
}
.hero-leaves {
    position: absolute;
    right: -10px;
    top: -12px;
    opacity: 0.24;
    pointer-events: none;
}
.hero-leaves-left {
    position: absolute;
    left: -18px;
    bottom: -18px;
    opacity: 0.16;
    pointer-events: none;
}
.ss-kicker {
    font-size: 0.74rem;
    font-weight: 800;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #FFDE59;
    margin-bottom: 4px;
}
.ss-title {
    font-family: 'Fraunces', Georgia, serif !important;
    font-size: 1.9rem;
    font-weight: 700;
    line-height: 1.15;
    margin: 0 0 6px 0;
    color: #FFFFFF;
}
.ss-sub {
    font-size: 0.92rem;
    color: rgba(255, 255, 255, 0.9);
    margin: 0;
}

.ss-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 15px 17px;
    margin-bottom: 12px;
    box-shadow: 0 2px 10px rgba(27, 78, 57, 0.04);
}
.ss-stat-val {
    font-family: 'Fraunces', Georgia, serif !important;
    font-size: 1.45rem;
    font-weight: 700;
    color: var(--forest);
    line-height: 1.1;
}
.ss-stat-lbl {
    font-size: 0.73rem;
    font-weight: 800;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 0.05em;
    margin-bottom: 4px;
}
.ss-tip {
    background: linear-gradient(135deg, #FFF5DB, #FFE7AE);
    border-left: 5px solid #FFB340;
    border-radius: 12px;
    padding: 12px 15px;
    font-size: 0.89rem;
    color: #3B2906;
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
    font-size: 0.85rem;
    font-weight: 700;
    margin-bottom: 4px;
}
.metric-track {
    height: 9px;
    background: #EAE5D6;
    border-radius: 999px;
    overflow: hidden;
}
.metric-fill { height: 100%; border-radius: 999px; }

.scanner-box {
    background: linear-gradient(155deg, #173F2E 0%, #1B4E39 100%);
    color: #FFFFFF;
    border-radius: 18px;
    padding: 18px;
    text-align: center;
    margin-bottom: 12px;
}
.scanner-reticle {
    border: 1.5px dashed rgba(255, 222, 89, 0.65);
    background: rgba(10, 20, 14, 0.45);
    border-radius: 12px;
    padding: 18px 14px;
    margin-bottom: 10px;
}
.mono-code {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.78rem;
    letter-spacing: 0.14em;
    color: #FFDE59;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# Garment & Alternatives Data
# -----------------------------------------------------------------------------
GARMENTS = {
    "poly_knit": {
        "name": "Ribbed Polyester Knit",
        "brand": "Fast-Fashion Retail · #890412004512",
        "price": 1490,
        "score": 34,
        "tier": "red",
        "tier_label": "RED · High Impact (Needs Swap)",
        "verdict_title": "Red Light — High Environmental Impact",
        "verdict_explain": "Score 34/100 means this garment relies on virgin petroleum polyester with heavy water dye waste and unverified labor. Switching to a pre-loved or organic knit cuts impact by up to 88%.",
        "summary": "85% virgin polyester & 15% acrylic with high microplastic shedding and dye-house wastewater.",
        "care_ocr": "85% VIRGIN POLYESTER, 15% ACRYLIC · MACHINE WASH COLD · MADE IN TIER-3 FACILITY",
        "metrics": [
            ("Materials & Fibers", "85% Virgin Polyester · High Impact", 22, "#E04F3E"),
            ("Carbon Footprint", "13.9 kg CO2e · High", 28, "#E04F3E"),
            ("Water Usage", "2,400 Liters · Moderate-High", 40, "#FFB340"),
            ("Ethical Labor", "Unverified Supply Chain", 46, "#FFB340"),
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
        "tier_label": "YELLOW · Moderate Impact",
        "verdict_title": "Yellow Light — Moderate Impact",
        "verdict_explain": "Score 58/100 means mixed materials: decent wear life, but conventional cotton and polyester blend use substantial water and fossil fibers. Consider recycled cotton or thrift options.",
        "summary": "60% conventional cotton / 40% polyester fleece with moderate water footprint.",
        "care_ocr": "60% CONVENTIONAL COTTON, 40% POLYESTER · TUMBLE DRY LOW",
        "metrics": [
            ("Materials & Fibers", "60% Cotton / 40% Polyester · Mixed", 54, "#FFB340"),
            ("Carbon Footprint", "7.8 kg CO2e · Moderate", 60, "#FFB340"),
            ("Water Usage", "1,650 Liters · Moderate", 50, "#FFB340"),
            ("Ethical Labor", "Partial Tier-1 Audit · Good", 68, "#22A06B"),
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
        "tier_label": "GREEN · Eco-Friendly Choice",
        "verdict_title": "Green Light — Eco-Friendly Choice",
        "verdict_explain": "Score 82/100 means strong sustainability: 80% recycled denim with ozone finishing saves 80% water compared to conventional denim.",
        "summary": "80% post-consumer recycled denim & 20% organic cotton with ozone-wash finishing.",
        "care_ocr": "80% RECYCLED DENIM COTTON, 20% GOTS ORGANIC COTTON · LINE DRY",
        "metrics": [
            ("Materials & Fibers", "80% Recycled / 20% Organic · Great", 86, "#22A06B"),
            ("Carbon Footprint", "4.1 kg CO2e · Low", 80, "#22A06B"),
            ("Water Usage", "480 Liters (Ozone) · Low", 84, "#22A06B"),
            ("Ethical Labor", "SA8000 Certified · Verified", 78, "#22A06B"),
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
        "tier_label": "GREEN · Eco-Friendly Choice",
        "verdict_title": "Green Light — Eco-Friendly Choice",
        "verdict_explain": "Score 89/100 means top sustainability: 100% rain-fed GOTS flax linen, plant-based dye, and Fair Trade living-wage certification.",
        "summary": "100% European flax linen dyed with plant-based indigo; biodegradable fibers and Fair Trade stitching.",
        "care_ocr": "100% GOTS ORGANIC FLAX LINEN · NATURAL BOTANICAL DYE",
        "metrics": [
            ("Materials & Fibers", "100% GOTS Flax Linen · Great", 94, "#22A06B"),
            ("Carbon Footprint", "2.6 kg CO2e · Very Low", 88, "#22A06B"),
            ("Water Usage", "310 Liters (Rain-Fed) · Low", 91, "#22A06B"),
            ("Ethical Labor", "Fair Trade Living Wage · Verified", 84, "#22A06B"),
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
# Session State Initialization
# -----------------------------------------------------------------------------
defaults = {
    "screen": "Home",
    "active_item": "poly_knit",
    "points": 420,
    "water_saved": 10600,
    "co2_saved": 31.8,
    "chosen_alts": set(),
    "redeemed": {},
    "scans_count": 0,
    "high_score_scanned": False,
    "circular_actions": 0,
    "shared_count": 0,
    "unlocked_badges": set(),
    "newly_unlocked": [],
    "actions": [
        ("Scanned Organic Linen Skirt (89/100)", "+10 pts"),
        ("Swapped to Vintage Merino Knit", "+20 pts"),
        ("Re-wore Recycled Denim Jacket (5x)", "+15 pts"),
    ],
    "wardrobe": [
        {"item": "Organic Linen Skirt", "score": 89, "wears": 14, "status": "Eco Verified"},
        {"item": "Recycled Denim Jacket", "score": 82, "wears": 22, "status": "Eco Verified"},
        {"item": "Ribbed Polyester Knit", "score": 34, "wears": 3, "status": "Swap Suggested"},
    ],
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v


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


def render_coolors_strip():
    swatches = []
    for name, hx, role in COOLORS_PALETTE:
        swatches.append(
            f'<div style="background:#FFFFFF;border:1px solid rgba(27,78,57,0.14);border-radius:10px;overflow:hidden;">'
            f'<div style="height:26px;background:{hx};"></div>'
            f'<div style="padding:5px 7px;">'
            f'<div style="font-size:0.74rem;font-weight:800;color:#141C17;">{name}</div>'
            f'<div style="font-family:JetBrains Mono,monospace;font-size:0.68rem;color:#4A574D;">{hx}</div>'
            f'<div style="font-size:0.66rem;color:#6C786E;">{role}</div>'
            f'</div></div>'
        )
    grid_html = (
        '<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:6px;">'
        + "".join(swatches)
        + "</div>"
    )
    st.markdown(grid_html, unsafe_allow_html=True)
    st.markdown(f"**Open in Coolors.co:** [{COOLORS_URL}]({COOLORS_URL})")


def render_mobile_preview(height: int = 875):
    proto_path = Path(__file__).parent / "prototype" / "index.html"
    if proto_path.exists():
        html_src = proto_path.read_text(encoding="utf-8")
        # Force embed mode when rendered inside Streamlit iframe
        html_src = html_src.replace("<body>", '<body class="embed-mode">')
        components.html(html_src, height=height, scrolling=False)
    else:
        st.info("Mobile prototype file (`prototype/index.html`) not found.")


# -----------------------------------------------------------------------------
# Sidebar: Clean Gist + Live Impact Wallet (No cluttered colored item buttons)
# -----------------------------------------------------------------------------
with st.sidebar:
    st.markdown("### 🌿 SustainStyle · Gist")
    st.markdown(
        '<div style="background:#FFFFFF;border:1px solid rgba(27,78,57,0.15);border-radius:12px;padding:11px 13px;font-size:0.84rem;line-height:1.45;margin-bottom:10px;">'
        '<strong>What SustainStyle Does:</strong><br>'
        'Helps shoppers scan clothing tags, read an instant <strong>Traffic-Light Eco-Score</strong>, switch to greener or pre-loved alternatives, and earn <strong>GreenPoints &amp; Badges</strong>.'
        '</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div style="background:#FFFFFF;border:1px solid rgba(27,78,57,0.15);border-radius:12px;padding:10px 13px;font-size:0.82rem;line-height:1.55;margin-bottom:10px;">'
        '<strong>Traffic-Light Guide:</strong><br>'
        '🟢 <strong>75–100:</strong> Eco-Friendly<br>'
        '🟡 <strong>45–74:</strong> Moderate Impact<br>'
        '🔴 <strong>0–44:</strong> High Impact (Swap)'
        '</div>',
        unsafe_allow_html=True,
    )
    st.divider()
    st.markdown("**Live Impact Wallet**")
    st.metric("GreenPoints", f"{st.session_state.points:,} pts", "Level 3 · Circular Stylist")
    st.metric("Reward Badges", f"{len(st.session_state.unlocked_badges)} / {len(REWARD_BADGES)} unlocked")
    st.metric("Water Saved", f"{st.session_state.water_saved:,} L")
    st.divider()
    st.caption(f"Zene Sophie Anand · `1000442` · `12AI`\n[Coolors.co Palette]({COOLORS_URL})")

# -----------------------------------------------------------------------------
# TOPMOST NAVIGATION POINTERS ABOVE EVERYTHING (Home, Scan, Eco-Score, Swap, Points, Wardrobe, Mobile)
# -----------------------------------------------------------------------------
NAV_TABS = ["Home", "Scan", "Eco-Score", "Swap", "Points", "Wardrobe", "Mobile View"]
ICONS = {
    "Home": "🏠",
    "Scan": "📷",
    "Eco-Score": "🚦",
    "Swap": "♻️",
    "Points": "🌿",
    "Wardrobe": "🧥",
    "Mobile View": "📱",
}
nav_cols = st.columns(len(NAV_TABS))
for col, tab in zip(nav_cols, NAV_TABS):
    is_active = st.session_state.screen == tab
    if col.button(f"{ICONS[tab]} {tab}", key=f"nav_{tab}", type="primary" if is_active else "secondary", use_container_width=True):
        navigate(tab)
        st.rerun()

# Hero Banner (Below Topmost Navigation, with Subtle Botanical Leaves)
st.markdown(f"""
<div class="ss-hero">
  <svg class="hero-leaves" width="170" height="170" viewBox="0 0 120 120" fill="none">
    <path d="M104 14C64 14 34 44 34 84C74 84 104 54 104 14Z" fill="#DDE0BC"/>
    <path d="M34 84C56 62 80 38 104 14" stroke="#FFDE59" stroke-width="3" stroke-linecap="round"/>
    <path d="M98 78C76 74 58 84 52 104C74 106 94 96 98 78Z" fill="#FFB340"/>
  </svg>
  <svg class="hero-leaves-left" width="110" height="110" viewBox="0 0 100 100" fill="none">
    <path d="M12 86C42 86 64 64 64 34C34 34 12 56 12 86Z" fill="#22A06B"/>
  </svg>
  <div class="ss-kicker">GreenLab Innovations · SustainStyle FA-2 · Wear Better, Live Greener</div>
  <h1 class="ss-title">Good style. Better planet.</h1>
  <p class="ss-sub">Scan clothing tags, understand Red / Yellow / Green eco-scores at a glance, swap sustainably, and earn GreenPoints ({st.session_state.points:,} pts).</p>
</div>
""", unsafe_allow_html=True)

if st.session_state.newly_unlocked:
    earned_txt = " · ".join(st.session_state.newly_unlocked)
    st.success(f"🎉 New Reward Badge Unlocked: **{earned_txt}** — View all badges in the **Points** tab!")
    st.session_state.newly_unlocked = []

# -----------------------------------------------------------------------------
# SCREEN 1: HOME DASHBOARD + EMBEDDED MOBILE FORMAT PREVIEW
# -----------------------------------------------------------------------------
if st.session_state.screen == "Home":
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(f'<div class="ss-card" style="background:#E3F3F8;"><div class="ss-stat-lbl" style="color:#176682;">Water Saved</div><div class="ss-stat-val">{st.session_state.water_saved:,} L</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="ss-card" style="background:#EEF0D8;"><div class="ss-stat-lbl">CO2 Avoided</div><div class="ss-stat-val">{st.session_state.co2_saved:.1f} kg</div></div>', unsafe_allow_html=True)
    with c3:
        st.markdown(f'<div class="ss-card" style="background:#FFF6D6;"><div class="ss-stat-lbl" style="color:#8F5B00;">GreenPoints</div><div class="ss-stat-val">{st.session_state.points:,} pts</div></div>', unsafe_allow_html=True)
    with c4:
        st.markdown(f'<div class="ss-card" style="background:#E3F6EC;"><div class="ss-stat-lbl" style="color:#1B7A4B;">Reward Badges</div><div class="ss-stat-val">{len(st.session_state.unlocked_badges)} / {len(REWARD_BADGES)}</div></div>', unsafe_allow_html=True)

    st.markdown('<div class="ss-tip"><strong>🌱 Daily Impact Tip:</strong> One conventional cotton tee requires <strong>2,700 litres of water</strong>. Fast fashion produces 92M tonnes of textile waste/year (&lt;1% recycled).</div>', unsafe_allow_html=True)

    hc1, hc2 = st.columns(2)
    with hc1:
        if st.button("📷 Open Barcode & OCR Scanner", type="primary", use_container_width=True):
            navigate("Scan")
            st.rerun()
    with hc2:
        if st.button("🚦 Explore Red / Yellow / Green Eco-Scores", use_container_width=True):
            navigate("Eco-Score")
            st.rerun()

    st.markdown("#### Recent Garment Scans")
    for key in ["poly_knit", "blend_hoodie", "linen_skirt", "denim_jacket"]:
        item = GARMENTS[key]
        pill_cls = f"tp-{item['tier']}"
        col_a, col_b = st.columns([3.2, 1.3])
        with col_a:
            st.markdown(
                f'<div class="ss-card" style="margin-bottom:8px;padding:12px 15px;">'
                f'<div style="display:flex;justify-content:space-between;align-items:center;">'
                f'<div><div style="font-weight:800;font-size:0.95rem;">{item["name"]}</div>'
                f'<div style="font-size:0.8rem;color:#4A574D;">{item["brand"]}</div></div>'
                f'<span class="traffic-pill {pill_cls}">{item["score"]}/100</span>'
                f'</div></div>',
                unsafe_allow_html=True,
            )
        with col_b:
            st.write("")
            if st.button("View Score →", key=f"home_open_{key}", use_container_width=True):
                navigate("Eco-Score", key)
                st.rerun()

    with st.expander("🎨 Cohesive Colorway & Coolors.co Color Codes", expanded=False):
        st.caption("Inspired by the Canva botanical leaf aesthetic paired with bright marigold, sunbeam yellow, and fresh leaf accents.")
        render_coolors_strip()

    st.divider()
    st.markdown("### 📱 Interactive Mobile Format Preview")
    st.caption("Experience the complete SustainStyle mobile interface directly below (or open the **📱 Mobile View** tab above).")
    render_mobile_preview(height=875)

# -----------------------------------------------------------------------------
# SCREEN 2: HYBRID BARCODE + CARE-LABEL OCR SCANNER
# -----------------------------------------------------------------------------
elif st.session_state.screen == "Scan":
    st.markdown("### Meet your next piece.")
    st.caption("Hybrid Barcode + Care-Label OCR Scanner (1-tap guest scan, zero login wall).")

    scan_mode = st.radio("Select Scan Input Mode", ["Barcode Scan", "Fabric Tag OCR"], horizontal=True)

    if scan_mode == "Barcode Scan":
        st.markdown(
            '<div class="scanner-box">'
            '<div class="scanner-reticle">'
            '<div style="font-size:1.8rem;letter-spacing:2px;">||| || |||| ||| ||</div>'
            '<div class="mono-code">ALIGN HANGTAG BARCODE · READY</div>'
            '</div>'
            '<div style="font-size:0.84rem;opacity:0.9;">Select any Red, Yellow, or Green sample garment hangtag below (+10 GreenPoints)</div>'
            '</div>',
            unsafe_allow_html=True,
        )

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
        st.markdown(
            '<div class="scanner-box">'
            '<div class="scanner-reticle">'
            '<div style="font-size:0.95rem;font-weight:700;">CARE-LABEL OCR ACTIVE</div>'
            '<div class="mono-code" style="margin-top:6px;">DETECTING FIBER % &amp; DYE CERTIFICATION</div>'
            '</div>'
            '<div style="font-size:0.84rem;opacity:0.9;">Inspect extracted care-label text or paste custom fiber composition</div>'
            '</div>',
            unsafe_allow_html=True,
        )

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
# SCREEN 3: SIMPLE TRAFFIC-LIGHT ECO-SCORE (Red / Yellow / Green Switcher)
# -----------------------------------------------------------------------------
elif st.session_state.screen == "Eco-Score":
    st.markdown("### Traffic-Light Eco-Score")
    st.caption("Compare **Red (High Impact)**, **Yellow (Moderate)**, and **Green (Eco-Friendly)** garment ratings clearly:")

    tl_cols = st.columns(4)
    for col, key, lbl in [
        (tl_cols[0], "poly_knit", "🔴 Red · Knit (34)"),
        (tl_cols[1], "blend_hoodie", "🟡 Yellow · Hoodie (58)"),
        (tl_cols[2], "denim_jacket", "🟢 Green · Denim (82)"),
        (tl_cols[3], "linen_skirt", "🟢 Green · Linen (89)"),
    ]:
        is_sel = st.session_state.active_item == key
        if col.button(lbl, key=f"tl_pick_{key}", type="primary" if is_sel else "secondary", use_container_width=True):
            navigate("Eco-Score", key)
            st.rerun()

    item = GARMENTS[st.session_state.active_item]
    tp_cls = f"tp-{item['tier']}"
    banner_bg = {"red": "#FDECEB", "yellow": "#FFF4D6", "green": "#E3F6EC"}[item["tier"]]
    banner_border = {"red": "#E04F3E", "yellow": "#FFB340", "green": "#22A06B"}[item["tier"]]
    dots = {"red": "🔴 ⚪ ⚪", "yellow": "⚪ 🟡 ⚪", "green": "⚪ ⚪ 🟢"}[item["tier"]]

    st.markdown(
        f'<div class="ss-card" style="background:{banner_bg};border:1.5px solid {banner_border};">'
        f'<div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;margin-bottom:8px;">'
        f'<span class="traffic-pill {tp_cls}">{dots} &nbsp; {item["verdict_title"]}</span>'
        f'<strong style="font-family:Fraunces,serif;font-size:1.45rem;color:{banner_border};">{item["score"]} / 100</strong>'
        f'</div>'
        f'<div style="font-size:1.1rem;font-weight:800;color:#141C17;margin-bottom:4px;">{item["name"]} <span style="font-size:0.8rem;font-weight:600;color:#4A574D;">({item["brand"]})</span></div>'
        f'<div style="font-size:0.88rem;color:#273329;line-height:1.45;">{item["verdict_explain"]}</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

    bars_parts = ['<div class="ss-card"><div style="font-weight:800;font-size:0.95rem;margin-bottom:10px;">Simple 4-Factor Breakdown</div>']
    for label, detail, pct, color in item["metrics"]:
        bars_parts.append(
            f'<div class="metric-bar-wrap">'
            f'<div class="metric-bar-top"><span>{label}</span>'
            f'<span style="color:#4A574D;font-weight:600;">{detail} ({pct}/100)</span></div>'
            f'<div class="metric-track"><div class="metric-fill" style="width:{pct}%;background:{color};"></div></div>'
            f'</div>'
        )
    bars_parts.append("</div>")
    st.markdown("".join(bars_parts), unsafe_allow_html=True)

    with st.expander("🧮 Cost-Per-Wear & Longevity Calculator", expanded=True):
        wears = st.slider("Expected number of wears", min_value=3, max_value=80, value=12 if item["tier"] == "red" else 40, key="cpw_slider")
        cpw = item["price"] / wears
        st.write(f"**Retail Price:** ₹{item['price']:,}  |  **Cost-Per-Wear:** `₹{cpw:.0f} / wear` over {wears} wears")

    act_c1, act_c2 = st.columns([2, 1])
    with act_c1:
        if st.button(f"♻️ Find Your Greener Match ({len(item['alternatives'])} Options) →", type="primary", use_container_width=True):
            navigate("Swap")
            st.rerun()
    with act_c2:
        if st.button("📤 Share Score (+15 pts)", use_container_width=True):
            st.session_state.shared_count += 1
            add_points(15, f"Shared Eco-Score for {item['name']}")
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
        st.markdown(
            f'<div class="ss-card">'
            f'<div style="display:flex;justify-content:space-between;align-items:flex-start;gap:10px;">'
            f'<div><div style="font-size:0.74rem;font-weight:800;color:#1B4E39;text-transform:uppercase;letter-spacing:0.06em;">{alt["category"]}</div>'
            f'<div style="font-size:1.05rem;font-weight:800;margin:2px 0;">{alt["title"]}</div>'
            f'<div style="font-size:0.84rem;color:#4A574D;margin-bottom:8px;">{alt["note"]}</div></div>'
            f'<span class="traffic-pill tp-green">{alt["score"]}/100</span></div>'
            f'<div style="display:flex;gap:10px;flex-wrap:wrap;font-size:0.8rem;font-weight:700;color:#1B4E39;">'
            f'<span style="background:#EEF0D8;padding:4px 9px;border-radius:8px;">🌿 {alt["co2"]}</span>'
            f'<span style="background:#E3F3F8;padding:4px 9px;border-radius:8px;">💧 {alt["water"]}</span>'
            f'<span style="background:#FFF4D6;padding:4px 9px;border-radius:8px;">💳 {alt["price"]}</span>'
            f'</div></div>',
            unsafe_allow_html=True,
        )

        btn_txt = f"✓ Chosen (+{alt['pts']} pts logged)" if chosen else f"Choose & Earn +{alt['pts']} GreenPoints"
        if st.button(btn_txt, key=f"choose_{alt['id']}", disabled=chosen, use_container_width=True):
            st.session_state.chosen_alts.add(alt["id"])
            st.session_state.water_saved += 1800
            st.session_state.co2_saved = round(st.session_state.co2_saved + 9.4, 1)
            add_points(alt["pts"], f"Chose {alt['title']} ({alt['category']})")
            st.rerun()

# -----------------------------------------------------------------------------
# SCREEN 5: GREENPOINTS, REWARD BADGES & TIERED REWARDS
# -----------------------------------------------------------------------------
elif st.session_state.screen == "Points":
    pts = st.session_state.points
    next_lvl = 600 if pts < 600 else 1000
    lvl_name = "Level 3 · Circular Stylist" if pts < 600 else "Level 4 · Eco-Champion"
    pct = min(100, int((pts / next_lvl) * 100))

    st.markdown(
        f'<div class="ss-hero" style="margin-bottom:14px;">'
        f'<div class="ss-kicker">{lvl_name}</div>'
        f'<div class="ss-title" style="font-size:2.1rem;">{pts:,} GreenPoints</div>'
        f'<p class="ss-sub">{max(0, next_lvl - pts)} pts away from next tier ({pct}% complete)</p>'
        f'</div>',
        unsafe_allow_html=True,
    )
    st.progress(pct / 100)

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

    unlocked_cnt = len(st.session_state.unlocked_badges)
    st.markdown(f"#### Reward Badges ({unlocked_cnt} / {len(REWARD_BADGES)} Unlocked)")
    st.caption("Badges automatically unlock when you scan garments, achieve 80+ Eco-Scores, swap sustainably, or log circular actions.")
    for row_start in range(0, len(REWARD_BADGES), 2):
        b_cols = st.columns(2)
        for col, (bid, b_icon, b_title, b_desc) in zip(b_cols, REWARD_BADGES[row_start:row_start + 2]):
            is_unlocked = bid in st.session_state.unlocked_badges
            bg = "#E3F6EC" if is_unlocked else "#EFECE0"
            border = "1.5px solid #22A06B" if is_unlocked else "1px solid rgba(27,78,57,0.12)"
            status_badge = (
                "<span style='background:#22A06B;color:#FFFFFF;padding:2px 8px;border-radius:999px;font-size:0.72rem;font-weight:700;'>Unlocked ✓</span>"
                if is_unlocked
                else "<span style='background:#DDE0BC;color:#1B4E39;padding:2px 8px;border-radius:999px;font-size:0.72rem;font-weight:700;'>Locked</span>"
            )
            col.markdown(
                f'<div style="background:{bg};border:{border};border-radius:14px;padding:12px 14px;margin-bottom:10px;">'
                f'<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:4px;">'
                f'<span style="font-size:1.1rem;font-weight:800;">{b_icon} {b_title}</span>{status_badge}'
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
            extra = f"<br><span style='color:#1B7A4B;font-weight:700;'>Voucher Unlocked: {unlocked}</span>" if unlocked else ""
            st.markdown(
                f'<div class="ss-card" style="padding:12px 14px;margin-bottom:8px;">'
                f'<div style="font-weight:800;font-size:0.93rem;">{rtitle}</div>'
                f'<div style="font-size:0.8rem;color:#4A574D;">{rsub} · <strong>{rcost} pts</strong>{extra}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )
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
    feed_html = ['<div class="ss-card">']
    for act, delta in st.session_state.actions[:6]:
        color = "#1B7A4B" if delta.startswith("+") or delta == "Badge" else "#C97A00"
        feed_html.append(f'<div style="display:flex;justify-content:space-between;padding:7px 0;border-bottom:1px solid rgba(27,78,57,0.08);font-size:0.86rem;"><span>{act}</span><strong style="color:{color};">{delta}</strong></div>')
    feed_html.append("</div>")
    st.markdown("".join(feed_html), unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# SCREEN 6: DIGITAL WARDROBE AUDITOR
# -----------------------------------------------------------------------------
elif st.session_state.screen == "Wardrobe":
    st.markdown("### Digital Wardrobe Auditor")
    st.caption("Audit garments you already own, track wears, and earn GreenPoints for extending garment lifespan.")

    avg_score = sum(w["score"] for w in st.session_state.wardrobe) / len(st.session_state.wardrobe)
    st.markdown(f'<div class="ss-card"><div class="ss-stat-lbl">Wardrobe Eco Average</div><div class="ss-stat-val">{avg_score:.0f} / 100</div><div style="font-size:0.83rem;color:#4A574D;">{len(st.session_state.wardrobe)} audited garments tracked</div></div>', unsafe_allow_html=True)

    for idx, w in enumerate(st.session_state.wardrobe):
        wc1, wc2 = st.columns([3, 1.3])
        with wc1:
            st.markdown(
                f'<div class="ss-card" style="padding:12px 14px;margin-bottom:8px;">'
                f'<div style="font-weight:800;">{w["item"]} <span style="color:#1B4E39;font-size:0.82rem;">({w["score"]}/100)</span></div>'
                f'<div style="font-size:0.8rem;color:#4A574D;">Total Wears: <strong>{w["wears"]}x</strong> · Status: {w["status"]}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )
        with wc2:
            st.write("")
            if st.button("+1 Wear (+15 pts)", key=f"wear_{idx}", use_container_width=True):
                st.session_state.wardrobe[idx]["wears"] += 1
                st.session_state.circular_actions += 1
                add_points(15, f"Logged re-wear: {w['item']}")
                st.rerun()

# -----------------------------------------------------------------------------
# SCREEN 7: DEDICATED MOBILE FORMAT VIEW + COOLORS PALETTE
# -----------------------------------------------------------------------------
elif st.session_state.screen == "Mobile View":
    mv_left, mv_right = st.columns([1.15, 1.0])
    with mv_left:
        st.markdown("### 📱 Interactive Mobile Format")
        st.caption("Full SustainStyle experience inside a 390×844 mobile device frame—tap tabs inside the phone to test every flow.")
        render_mobile_preview(height=875)
    with mv_right:
        st.markdown("### 🎨 Cohesive Colorway & Coolors.co Codes")
        st.caption("Warm botanical leaf colorway with bright marigold, sunbeam yellow, and emerald accents.")
        render_coolors_strip()
        st.divider()
        st.markdown(
            '<div class="ss-card" style="background:#EEF0D8;">'
            '<strong>Included in Mobile Format:</strong>'
            '<ul style="margin:6px 0 0 18px;font-size:0.86rem;line-height:1.55;">'
            '<li>Topmost Home, Scan, Eco-Score, Swap &amp; Points tabs</li>'
            '<li>Hybrid Barcode + Fabric Tag OCR scanner</li>'
            '<li>Red / Yellow / Green Traffic-Light Eco-Score switcher</li>'
            '<li>Pre-Loved, Ethical &amp; Rental swap matching</li>'
            '<li>6 Automatic Reward Badges + Redeemable Eco-Rewards</li>'
            '</ul></div>',
            unsafe_allow_html=True,
        )

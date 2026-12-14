# SustainStyle — Justinmind Setup & Prototype Build Guide (FA-2)

**Student:** Zene Sophie Anand (`1000442` · Grade `12AI`)  
**Course:** Critical and Creative Thinking (`IADAI203`)  
**Color Palette (Coolors.co):** https://coolors.co/0f3d2e-148f77-e9c46a-f4a261-e76f51-faf7f2  
**Brand Logo & App Icon:** `justinmind_kit/logo/sustainstyle_logo.svg` & `sustainstyle_icon.svg`

---

## 1. Create the Justinmind Mobile Project
1. Open **Justinmind** → **New Prototype** → **Mobile** → **iPhone 14 / 15 (`390 × 844 px`)**.
2. Create **8 Screens** in the Screens panel:
   - `01_Home`
   - `02_Scan`
   - `03a_EcoScore_Red`
   - `03b_EcoScore_Yellow`
   - `03c_EcoScore_Green`
   - `04_Swap`
   - `05_Points_Badges`
   - `06_Achievement_Popup` (Sustainability ribbon, threads & Eco-Coins celebration)

---

## 2. Import Editable Vector Screens (`screens/*.svg`)
Justinmind accepts pasted SVG code as editable vector layers, or direct `.svg` drag-and-drop:
- **Recommended (Editable Layers):** Open each `.svg` file in `justinmind_kit/screens/` in a text editor, copy all `<svg>...</svg>` text, click the matching Justinmind screen, and press **`Cmd + V`** (`Edit > Paste`). Every group (`Top_Navigation_Tabs`, `Hero_Banner`, `Scanner_Card`, `Traffic_Light_Switcher`, `Reward_Badges_Section`, `Bottom_Navigation`) imports cleanly!
- **Quick Alternative:** Drag and drop each `.svg` directly onto its matching screen canvas at `(0, 0)` with size `390 × 844`.

---

## 3. Import Data Masters (`data/*.csv`)
In Justinmind's **Data Masters** tab (`+ > Import CSV`):
1. `garments.csv` → Data Master `Garments`
2. `alternatives.csv` → Data Master `Alternatives`
3. `reward_badges.csv` → Data Master `RewardBadges`
4. `eco_rewards.csv` → Data Master `EcoRewards`

---

## 4. Wire Interactive Variables & Events
Create these **Variables** in the **Variables** panel:
- `GreenPoints` = `420`
- `BadgeCount` = `0`
- `Badge_FirstScan` = `false`
- `Badge_Eco80` = `false`
- `Badge_Swapper` = `false`
- `Badge_ReWear` = `false`

Add **On Tap** events (using transparent **Hotspot** widgets or the pasted SVG groups):

| Screen | Element Tapped | Justinmind Events |
|---|---|---|
| All Screens | `Nav_home` / `Brand_Logo` | **Link To** → `01_Home` (Slide Right) |
| All Screens | `Nav_scan` | **Link To** → `02_Scan` (Slide Left) |
| All Screens | `Nav_score` | **Link To** → `03a_EcoScore_Red` |
| All Screens | `Nav_swap` | **Link To** → `04_Swap` |
| All Screens | `Nav_points` / `Header_Coins_Pill` | **Link To** → `05_Points_Badges` |
| `01_Home` | `CTA_Open_Scanner` | **Link To** → `02_Scan` |
| `01_Home` | `Ribbed Polyester Knit` row | **Link To** → `03a_EcoScore_Red` |
| `01_Home` | `Cotton-Poly Hoodie` row | **Link To** → `03b_EcoScore_Yellow` |
| `01_Home` | `Organic Linen Skirt` row | **Link To** → `03c_EcoScore_Green` |
| `02_Scan` | `CTA_Scan_Now` / `Knit · 34` | **Set Value** `GreenPoints = GreenPoints + 10`, `Badge_FirstScan = true` → **Link To** → `03a_EcoScore_Red` |
| `02_Scan` | `Hoodie · 58` tag | **Set Value** `GreenPoints = GreenPoints + 10`, `Badge_FirstScan = true` → **Link To** → `03b_EcoScore_Yellow` |
| `02_Scan` | `Linen · 89` tag | **Set Value** `GreenPoints = GreenPoints + 10`, `Badge_FirstScan = true`, `Badge_Eco80 = true` → **Link To** → `03c_EcoScore_Green` |
| `03a/b/c` | `Red (34)` / `Yellow (58)` / `Green (89)` buttons | **Link To** → `03a_EcoScore_Red` / `03b_EcoScore_Yellow` / `03c_EcoScore_Green` (Fade) |
| `03a/b/c` | `CTA_See_Swaps` | **Link To** → `04_Swap` |
| `04_Swap` | `Choose (+20 pts)` / `Choose (+25 pts)` | **Set Value** `GreenPoints = GreenPoints + 20`, `Badge_Swapper = true` → **Change Style** to `#22A06B` |
| `05_Points_Badges` | `Re-Wear (+15 pts)` / `Repair (+30)` | **Set Value** `GreenPoints = GreenPoints + 15`, `Badge_ReWear = true` → **Show** `Re-Wear Pioneer` Unlocked state |
| `05_Points_Badges` | `Redeem 400 / 350 / 250` | **Condition:** `GreenPoints >= cost` → **Set Value** `GreenPoints = GreenPoints - cost` → **Link To** `06_Achievement_Popup` |
| `06_Achievement_Popup` | `CTA_Continue` | **Link To** → `05_Points_Badges` (Fade) |

---

## 5. Publish Your Shareable Justinmind Link
1. Click **Simulate** (top-right) to test the full flow.
2. Click **Share > Publish to Justinmind Cloud** (or **Export > Export to HTML**) to generate your official **Working Functional Prototype Link** for the FA-2 submission checklist.

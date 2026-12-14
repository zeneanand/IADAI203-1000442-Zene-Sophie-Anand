# SustainStyle — Interactive Prototype (FA-2)

**Course:** Critical and Creative Thinking (`IADAI203`)  
**Student:** Zene Sophie Anand (`1000442` · Grade `12AI`)  
**Client Scenario:** GreenLab Innovations Pvt. Ltd.  
**FA-1 Canva Blueprint:** [SustainStyle Whiteboard (FA-1)](https://www.canva.com/design/DAHb5Ul9ZZs/4TcYnBWvnDHQtsARqI1j9A/edit)  
**Live Streamlit Prototype:** [Launch SustainStyle App](https://iadai203-1000442-zene-sophie-anand-afvxjyqwbfpme5ehs64zdi.streamlit.app/)

---

## What Was Built in FA-2

Translating the FA-1 Morphological Chart MVP path, SCAMPER ideation, and Storyboard into a working, user-tested interactive prototype:

1. **Live Streamlit Web Prototype (`app.py`)**
   - **Home Dashboard (`"Good style. Better planet."`):** Live Water Saved (`10,600 L`), CO₂ Avoided (`31.8 kg`), GreenPoints (`420 pts`), daily impact tip, and clickable recent garment scans.
   - **Hybrid Barcode + Care-Label OCR Scanner:** 1-tap guest scan (no login wall) with mode toggle between `Barcode Scan` and `Fabric Tag OCR`.
   - **Fashion Nutrition Label (`Eco-Score`):** 0–100 Traffic-Light rating (Red / Yellow / Green), 4-metric breakdown (`Materials`, `Carbon Footprint`, `Water Usage`, `Ethical Labor`), interactive **Cost-Per-Wear** calculator, and **Social Impact Sharing** (`+15 pts`).
   - **AI Greener Alternatives (`Swap`):** Filterable *Pre-Loved Match*, *Certified Ethical*, and *Local Rental* recommendations (`Vintage Merino Ribbed Knit`, `Organic Cotton Fisherman Knit`, `Weekend Capsule Knit Rental`).
   - **GreenPoints & Circular Actions (`Points`):** Level 3 → 4 progress bar, circular actions (`Re-wore Existing Outfit +15 pts`, `Repaired/Donated +30 pts`), and redeemable tiered rewards (`₹200 Tailor & Repair Voucher`, `15% Off Verified Thrift Credit`, `Plant 2 Mangroves`).
   - **Digital Wardrobe Auditor (`Wardrobe`):** Track garment wears and extend wardrobe lifespan.

2. **Mobile HTML Prototype (`prototype/index.html` & `prototype/v1_baseline.html`)**
   - Standalone 390×844 mobile-framed click-through prototype + pre-testing v1.0 baseline.

3. **UI Screenshots (`screenshots/`)**
   - All final v2.0 screen flows (`01_`–`05_`) plus v1.0 pre-testing baselines (`before_01_`–`before_03_`).

4. **UX Design Journal (`SustainStyle_UX_Design_Journal_FA2.pdf`)**
   - Complete 6-page submission PDF with User Personas, Design Rationale, Visual System, App UI Flows, Stage 7 User Testing Log (3 testers), and Before-and-After Refinements.

---

## Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

# Classic Engineering Ltd - Website

A modern, responsive, high-performance website inspired by **[Classic Engineering Ltd](https://www.celbn.com/)**.

Built with **HTML5, CSS3, Bootstrap 5.3, and Vanilla JavaScript**.

---

## 🚀 Features & Architecture

1. **Adaptive Sticky Header & Topbar:**
   - Primary Blue brand topbar (`#1897D6`) with contact info, office hours, social links, and ERP Portal quick link.
   - Smoothly collapses on scroll with backdrop-filter blur and shadow.
2. **Hero Carousel with 5 Segmented Progress Bars:**
   - 5 full-screen slides covering **Power Plants**, **Substations**, **Transformers**, **Switchgear**, and **Factory Unit 1**.
   - Segmented interactive progress indicators (`01` to `05`) with play/pause and custom next/previous circular controls.
3. **Core Capabilities Grid (Why Choose Us):**
   - 4-card pillar grid, including the signature solid burgundy accent card for **Comprehensive Testing & Commissioning up to 400kV**.
4. **Corporate About & Animated Stat Counters:**
   - Highlighting **300+ Specialized Engineers**, **500+ Professionals**, and the **90,000 Sq. Ft. Manufacturing Plant**.
   - Smooth numerical counter animation powered by JavaScript `IntersectionObserver`.
5. **Solutions & Heavy Manufacturing Showcase:**
   - High Voltage Substations (AIS & GIS up to 400kV).
   - Turnkey Power Plants EPC & EBoP.
   - BUET & CPRI Type-Tested Transformers (Up to 33kV & 35 MVA).
   - MV & LV Switchgear Panels (VCB, ACB, MCC, PDB, ATS).
   - Substation SCADA Systems (IEC 61850).
   - Testing & Commissioning (400kV).
6. **Proud Projects Gallery with Dynamic Filtering:**
   - Live interactive filter tabs: *All Projects*, *Substations*, *Power Plants*, *Solar Energy*, *Industrial SCADA*.
   - Badges for `Govt. Project` and `Private Project`.
7. **Client & Partners Infinite Marquee:**
   - Seamless loop featuring national utilities and conglomerates: PGCB, BPDB, DESCO, BREB, Walton, Akij Group, BAT, BSRM, Confidence Power, etc.
8. **Latest News & Contract Announcements:**
   - Highlights of recent agreements with PGCB, Norinco, etc.
9. **Interactive Contact & Careers Page:**
   - Contact form with validation, inquiry topic selection, and instant feedback.
   - Google Map embed for the Evergreen Plaza, Tejgaon I/A, Dhaka office.
   - Career opportunities section with open engineering roles.
10. **Circular Scroll-to-Top Progress Meter:**
    - Floating circular meter tracking scroll progress percentage with SVG stroke.

---

## 📂 Project Structure

```
celbn website/
├── index.html          # Main homepage
├── about.html          # About Us, Leadership, Factory Unit 1, Milestones
├── solutions.html      # Detailed Solutions & Manufacturing specs
├── projects.html       # Filterable Project Portfolio Gallery
├── contact.html        # Contact Details, Inquiry Form & Career Openings
├── css/
│   └── style.css       # Custom master styling & design tokens
├── js/
│   └── main.js         # Slider logic, scroll events, counters, filters
└── assets/
    └── images/         # Place your local images here when replacing demo pictures
```

---

## 🖼️ How to Change Demo Pictures

Currently, high-quality curated engineering demo pictures from Unsplash are linked in the HTML files. You can replace them with your own local images anytime.

### 1. Place your real images in `assets/images/`:
- `assets/images/hero-powerplant.jpg`
- `assets/images/hero-substation.jpg`
- `assets/images/hero-transformer.jpg`
- `assets/images/hero-switchgear.jpg`
- `assets/images/hero-factory.jpg`
- `assets/images/about-engineers.jpg`
- `assets/images/factory-plant.jpg`
- `assets/images/project-chandpur.jpg`
- `assets/images/project-payra.jpg`
- `assets/images/project-solar.jpg`

### 2. Replace the URLs in the HTML files:

#### Hero Slider (in `index.html` lines ~180-280):
- **Slide 1 (Power Plants):** replace `https://images.unsplash.com/...` with `assets/images/hero-powerplant.jpg` (Recommended: `1920x1080px`)
- **Slide 2 (Substations):** replace with `assets/images/hero-substation.jpg` (Recommended: `1920x1080px`)
- **Slide 3 (Transformers):** replace with `assets/images/hero-transformer.jpg` (Recommended: `1920x1080px`)
- **Slide 4 (Switchgear):** replace with `assets/images/hero-switchgear.jpg` (Recommended: `1920x1080px`)
- **Slide 5 (Factory):** replace with `assets/images/hero-factory.jpg` (Recommended: `1920x1080px`)

#### About Us Section:
- Substation site engineers photo: replace with `assets/images/about-engineers.jpg` (Recommended: `1000x800px` or `4:3`)

#### Projects Gallery (in `index.html` and `projects.html`):
- Replace the `src` attribute of the `<img>` tags inside `.rv-project-thumb` (Recommended: `700x500px`).

---

## 🎨 Color Palette Reference

- **Primary Blue:** `#1897D6` (Website Primary Brand Color)
- **Around "C" Shape:** `#BEE3F9` (Soft Ice Sky Blue Badge Background)
- **Power Red / Red-Orange:** `#E5252A` (Power Sign & Classic Engineering Ltd Text)
- **Dark Slate (Headings/Banners):** `#0c1e21`
- **Dark Charcoal (Footer):** `#161616`
- **Body Text:** `#1f2937`
- **Light Tint:** `#f8fafc` & `#edf7fc`
- **Govt. Badge:** `#fee2e2` (text: `#991b1b`)
- **Private Badge:** `#d4efff` (text: `#095a85`)

---

## 🌐 Opening the Website

Simply double click `index.html` to open it in any web browser (Chrome, Edge, Firefox, Safari). No build tools or backend server required!

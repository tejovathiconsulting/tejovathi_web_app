# Tejovathi Web (Tejovathi Consulting LLP Theme for Frappe / ERPNext 16)

A Frappe / ERPNext v16 website theme and page-builder app for **Tejovathi Consulting LLP** (`Inner Shift™`):

1. **Brand Identity & Layout (`Website Theme "Tejovathi"`):**
   - Displays the **Tejovathi Consulting LLP** logo (`tejovathi-consulting-logo.png`) in the sticky navigation header, footer brand extension, and browser favicons (`favicon.png`, `favicon-256.png`, `apple-touch-icon.png`).
   - Responsive Flexbox sticky-footer layout (`website.scss`) with full-bleed Page Builder bands (`full_width=1`) so the footer always stays cleanly anchored below page content across desktop, tablet, and mobile viewports.
2. **13 Semantic HTML5 Page-Builder Blocks (`Desk > Website > Web Template`, named `TJ ...`):**
   - Hero (with framed editorial photography & fallback), Audience Split, Outcome Stats, Solution Cards, Challenge-to-Outcome Rows, Tile Grids, Process Steps, Assessment Catalogue, Testimonials, Client Strip, Leadership Team, Feature List, and Call-to-Action Band.
3. **25 Starter Pages Preserved:**
   - Complete site structure across Home, Organisations, HR Consulting, Learning & Development, Psychometric Assessments, 8 Industries, 8 Use Cases, For Individuals, and About.

## Install / Upgrade on ERPNext 16

```bash
# 1. Unzip and initialize git repository (bench get-app clones from git)
unzip tejovathi_web_erpnext16_v2.zip
cd tejovathi_web_app && git init && git add . && git commit -m "Tejovathi Web Theme v2"

# 2. Install or update on your Frappe / ERPNext 16 bench
bench get-app /path/to/tejovathi_web_app
bench --site yoursite install-app tejovathi_web
bench build --app tejovathi_web
bench --site yoursite clear-cache
```

To re-apply the updated theme, header logo, favicon, and full-width page layouts on an existing site:

```bash
bench --site yoursite execute tejovathi_web.install.setup_site --kwargs "{'overwrite_pages': 1, 'reset_navigation': 1}"
bench build --app tejovathi_web
bench --site yoursite clear-cache
```

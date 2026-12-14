"""Site set-up for the Tejovathi Consulting LLP / Inner Shift website: theme, navigation, footer and starter pages.

Run automatically after `bench install-app tejovathi_web`. Safe to re-run:
    bench --site <site> execute tejovathi_web.install.setup_site
    bench --site <site> execute tejovathi_web.install.setup_site --kwargs "{'overwrite_pages': 1, 'reset_navigation': 1}"
"""
import frappe

THEME = "Tejovathi"
IMG = "/assets/tejovathi_web/images"

# Bootstrap variables, applied before Frappe's SCSS is imported.
OVERRIDES = """\
$primary: #006BB1;
$secondary: #6B6E72;
$success: #3F7F3A;
$warning: #F28A0A;
$dark: #092847;
$body-color: #092847;
$headings-color: #092847;
$link-color: #006BB1;
$link-hover-color: #005295;
$navbar-bg: #ffffff;
"""

BRAND_HTML = (
    f'<span class="tj-brand-lockup">'
    f'<img src="{IMG}/tejovathi-consulting-logo.png" alt="Tejovathi Consulting LLP" class="tj-brand__logo">'
    f'<span class="tj-brand"><b>Tejovathi Consulting LLP</b><small>Inner Shift™ • Engineering Your Future</small></span>'
    f'</span>'
)

FAVICON_HEAD_HTML = (
    f'<link rel="icon" type="image/png" sizes="64x64" href="{IMG}/favicon.png">\n'
    f'<link rel="icon" type="image/png" sizes="256x256" href="{IMG}/favicon-256.png">\n'
    f'<link rel="apple-touch-icon" sizes="180x180" href="{IMG}/apple-touch-icon.png">'
)

# (label, url, parent_label, right)
NAVBAR = [
    ("For Organisations", "", "", 0),
    ("Overview", "/organisations", "For Organisations", 0),
    ("HR Consulting", "/solutions/hr-consulting", "For Organisations", 0),
    ("Learning & Development", "/solutions/learning-and-development", "For Organisations", 0),
    ("Psychometric Assessments", "/solutions/psychometric-assessments", "For Organisations", 0),
    ("Solutions by Industry", "/industries", "For Organisations", 0),
    ("Solutions by Use Case", "/use-cases", "For Organisations", 0),
    ("For Individuals", "/individuals", "", 0),
    ("About", "/about", "", 0),
    ("Insights", "/blog", "", 0),
]
FOOTER = [
    ("Organisations", "", "", 0),
    ("HR Consulting", "/solutions/hr-consulting", "Organisations", 0),
    ("Learning & Development", "/solutions/learning-and-development", "Organisations", 0),
    ("Psychometric Assessments", "/solutions/psychometric-assessments", "Organisations", 0),
    ("Industries", "/industries", "Organisations", 0),
    ("Use Cases", "/use-cases", "Organisations", 0),
    ("Individuals", "", "", 0),
    ("Personal Coaching & Mentoring", "/individuals", "Individuals", 0),
    ("Company", "", "", 0),
    ("About Tejovathi Consulting", "/about", "Company", 0),
    ("Insights", "/blog", "Company", 0),
    ("Contact", "/contact", "Company", 0),
]


def after_install():
    setup_site()


def setup_site(overwrite_pages=0, reset_navigation=1):
    setup_theme()
    setup_website_settings(int(reset_navigation))
    from tejovathi_web.pages import create_pages

    create_pages(overwrite=int(overwrite_pages))
    frappe.db.commit()
    frappe.clear_cache()


def setup_theme():
    doc = frappe.get_doc("Website Theme", THEME) if frappe.db.exists("Website Theme", THEME) else frappe.new_doc("Website Theme")
    doc.theme = THEME
    doc.custom = 1
    doc.google_font = "Poppins"
    doc.font_properties = "wght@300;400;500;600;700"
    doc.font_size = "16px"
    doc.button_rounded_corners = 1
    doc.button_shadows = 0
    doc.button_gradients = 0
    doc.custom_overrides = OVERRIDES
    try:
        doc.save(ignore_permissions=True)
    except Exception:
        frappe.log_error(title="Tejovathi Web: theme compile failed")
        print(
            "\n[tejovathi_web] The Website Theme could not be compiled. Run `bench build --app tejovathi_web`, then open "
            "Website Theme > Tejovathi and click Save."
        )


def setup_website_settings(reset_navigation=1):
    ws = frappe.get_doc("Website Settings")
    ws.website_theme = THEME
    ws.home_page = "home"
    ws.title_prefix = "Tejovathi Consulting LLP"
    ws.brand_html = BRAND_HTML
    ws.favicon = f"{IMG}/favicon.png"
    if hasattr(ws, "footer_logo"):
        ws.footer_logo = f"{IMG}/tejovathi-consulting-logo.png"
    if hasattr(ws, "head_html"):
        existing_head = ws.head_html or ""
        if "apple-touch-icon.png" not in existing_head:
            ws.head_html = (existing_head + "\n" + FAVICON_HEAD_HTML).strip()
    ws.copyright = "Tejovathi Consulting LLP"
    ws.call_to_action = "Talk to us"
    ws.call_to_action_url = "/contact"
    ws.hide_footer_signup = 1
    if reset_navigation:
        ws.set("top_bar_items", [])
        for label, url, parent, right in NAVBAR:
            ws.append("top_bar_items", {"label": label, "url": url, "parent_label": parent, "right": right})
        ws.set("footer_items", [])
        for label, url, parent, right in FOOTER:
            ws.append("footer_items", {"label": label, "url": url, "parent_label": parent, "right": right})
    ws.flags.ignore_validate = True
    ws.save(ignore_permissions=True)

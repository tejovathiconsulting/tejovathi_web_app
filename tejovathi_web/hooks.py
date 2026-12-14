app_name = "tejovathi_web"
app_title = "Tejovathi Web"
app_publisher = "Tejovathi Consulting LLP"
app_description = "Inner Shift website theme, page-builder blocks and starter pages for Frappe / ERPNext 16"
app_email = "hello@tejovathi.com"
app_license = "mit"
required_apps = ["frappe"]

# The theme stylesheet lives in public/scss/website.scss. Frappe finds it automatically and
# includes it in every Website Theme (untick it under "Included Theme Files" to exclude it).

# Creates the "Tejovathi" Website Theme, navigation, footer and starter pages on install.
after_install = "tejovathi_web.install.after_install"

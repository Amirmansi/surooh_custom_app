from . import __version__ as app_version

app_name = "surooh_custom_app"
app_title = "Surooh app"
app_publisher = "Ehsub"
app_description = "Surooh Custom App for new features and modifications"
app_email = "info@ehsub.com"
app_license = "ehusb ltd"

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/surooh_custom_app/css/surooh_custom_app.css"
# app_include_js = "/assets/surooh_custom_app/js/surooh_custom_app.js"

# include js, css files in header of web template
# web_include_css = "/assets/surooh_custom_app/css/surooh_custom_app.css"
# web_include_js = "/assets/surooh_custom_app/js/surooh_custom_app.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "surooh_custom_app/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
doctype_js = {"Account" : "surooh_app/doctype/account/account.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
#doctype_tree_js = {"Account" : "surooh_app/doctype/account/account_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
#	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
#	"methods": "surooh_custom_app.utils.jinja_methods",
#	"filters": "surooh_custom_app.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "surooh_custom_app.install.before_install"
# after_install = "surooh_custom_app.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "surooh_custom_app.uninstall.before_uninstall"
# after_uninstall = "surooh_custom_app.uninstall.after_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "surooh_custom_app.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
#	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
#	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
#	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

doc_events = {
	"Budget Details": {
		"on_cancel": "surooh_custom_app.surooh_app.doctype.budget_details.budget_details.on_cancel",
		"on_trash": "surooh_custom_app.surooh_app.doctype.budget_details.budget_details.on_trash"
	}
	#"Account":{
	#	"before_save ":"surooh_custom_app.surooh_app.doctype.account.account.before_save "
	#}
}

# Scheduled Tasks
# ---------------

# scheduler_events = {
#	"all": [
#		"surooh_custom_app.tasks.all"
#	],
#	"daily": [
#		"surooh_custom_app.tasks.daily"
#	],
#	"hourly": [
#		"surooh_custom_app.tasks.hourly"
#	],
#	"weekly": [
#		"surooh_custom_app.tasks.weekly"
#	],
#	"monthly": [
#		"surooh_custom_app.tasks.monthly"
#	],
# }

# Testing
# -------

# before_tests = "surooh_custom_app.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
#	"frappe.desk.doctype.event.event.get_events": "surooh_custom_app.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
#	"Task": "surooh_custom_app.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["surooh_custom_app.utils.before_request"]
# after_request = ["surooh_custom_app.utils.after_request"]

# Job Events
# ----------
# before_job = ["surooh_custom_app.utils.before_job"]
# after_job = ["surooh_custom_app.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
#	{
#		"doctype": "{doctype_1}",
#		"filter_by": "{filter_by}",
#		"redact_fields": ["{field_1}", "{field_2}"],
#		"partial": 1,
#	},
#	{
#		"doctype": "{doctype_2}",
#		"filter_by": "{filter_by}",
#		"partial": 1,
#	},
#	{
#		"doctype": "{doctype_3}",
#		"strict": False,
#	},
#	{
#		"doctype": "{doctype_4}"
#	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
#	"surooh_custom_app.auth.validate"
# ]

// Copyright (c) 2024, Ehsub and contributors
// For license information, please see license.txt
frappe.provide("erpnext.accounts.dimensions");

frappe.ui.form.on('Budget Details', {
	
	onload: function(frm) {
		frm.set_query("account", "accounts", function() {
			return {
				filters: {
					company: frm.doc.company,
					report_type: "Profit and Loss",
					is_group: 0
				}
			};
		});

		frm.set_query("monthly_distribution", function() {
			return {
				filters: {
					fiscal_year: frm.doc.fiscal_year
				}
			};
		});

		erpnext.accounts.dimensions.setup_dimension_filters(frm, frm.doctype);
	},

	refresh: function(frm) {
		frm.trigger("toggle_reqd_fields")
	},

	budget_against: function(frm) {
		frm.trigger("set_null_value")
		frm.trigger("toggle_reqd_fields")
	},

	

	set_null_value: function(frm) {
		if(frm.doc.budget_against == 'Cost Center') {
			frm.set_value('project', null)
		} else {
			frm.set_value('cost_center', null)
		}
	},

	toggle_reqd_fields: function(frm) {
		frm.toggle_reqd("cost_center", frm.doc.budget_against=="Cost Center");
		frm.toggle_reqd("project", frm.doc.budget_against=="Project");
	},
	before_submit:function(frm){
		handleIdName(frm);
	},
	on_submit: function(frm) {
        frappe.call({
            method: "surooh_custom_app.surooh_app.doctype.budget_details.budget_details.update_or_create_budget_details",
            args: { 
                doc: frm.doc.name // Pass the document name to the Python function
            },
            callback: function(r) {
                if (!r.exc && r.message) {
                    // Handle success
                    frappe.show_alert('Budget document created/updated successfully.', 5);
                } else {
                    // Handle error
                    frappe.msgprint('Failed to create/update budget document: ' + r.exc || r.message);
                }
            }
        });
    },




});

function update_or_create_budget_details(frm) {
	frappe.model.open_mapped_doc({
		method: "surooh_custom_app.surooh_app.doctype.budget_details.budget_details.update_or_create_budget_details",
		frm: frm
	})
}

function handleIdName(frm) { 
    if (frm.doc.id_name) {
        frm.set_value("id_name", null); // Clear existing value
    } 
    frm.set_value("id_name", frm.doc.name); 
}


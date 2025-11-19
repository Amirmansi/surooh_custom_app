// Copyright (c) 2024, Ehsub and contributors
// For license information, please see license.txt

frappe.ui.form.on('Advanced Payment Request', {
	 setup: function(frm) {
		frm.set_query("party_type", function() {
			return {
				query: "erpnext.setup.doctype.party_type.party_type.get_party_type",
			};
		});
	}
});

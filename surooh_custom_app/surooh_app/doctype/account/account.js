frappe.ui.form.on('Account', {
    before_save: function(frm) {
        if (!frm.doc.is_group) { // Child account
            findAndUpdateChildNumber(frm); 
        } else  { // New parent account
            findAndUpdateParentNumber(frm);
        }
    },
    
});

function findAndUpdateChildNumber(frm) {
    const parentAccount = frm.doc.parent_account;

    // Ensure the parent account field is populated
    if (!parentAccount) { 
        console.warn("Child account requires a parent account."); 
        return; 
    }

    frappe.call({
        method: "frappe.client.get_list",
        args: {
            doctype: "Account",
            fields: ["account_number"], // Fetch only the account number
            filters: { parent_account: parentAccount, is_group: 0 },
            order_by: "account_number desc",
        },
        callback: function(r) {
            if (!r.exc && r.message) {
                console.log('r.message', r.message);
                const childAccountNumbers = r.message.map(child => parseInt(child.account_number, 10));
                console.log('childAccountNumbers', childAccountNumbers);

                if (childAccountNumbers.length > 0) {
                    // Find the maximum child account number and increment it by 1
                    let nextChildNumber = Math.max(...childAccountNumbers) + 1;
                    console.log('nextChildNumber', nextChildNumber);

                    const paddedNumber = String(nextChildNumber).padStart(childAccountNumbers[0].toString().length, '0');
                    console.log('paddedNumber', paddedNumber);

                    cur_frm.set_value('account_number', paddedNumber);
                } else {
                    // If no child accounts exist, get the selected parent account number
                    frappe.call({
                        method: "frappe.client.get_value",
                        args: {
                            doctype: "Account",
                            filters: { name: parentAccount },
                            fieldname: ["account_number"]
                        },
                        callback: function(parentAccountNumber) {
                            if (!parentAccountNumber.exc && parentAccountNumber.message && parentAccountNumber.message.account_number) {
                                let nextParentNumber = parseInt(parentAccountNumber.message.account_number) + 1;
                                const paddedNumber = String(nextParentNumber).padStart(parentAccountNumber.message.account_number.length, '0');
                                console.log('paddedNumber', paddedNumber);
                                cur_frm.set_value('account_number', paddedNumber);
                            } else {
                                console.warn("Parent account number not found.");
                            }
                        }
                    });
                }
            }
        }
    });
}

function findAndUpdateParentNumber(frm) {
    const parentAccount = frm.doc.parent_account;

    if (!parentAccount) {
        console.warn("Parent account requires a parent account."); 
        return;
    }

    frappe.call({
        method: "frappe.client.get_list",
        args: {
            doctype: "Account",
            fields: ["account_number"],
            filters: { parent_account: parentAccount,is_group:1 },  
            order_by: "account_number asc",
            limit: 1 
        },
        callback: function(r) {
            if (!r.exc && r.message && r.message.length > 0) {
                const latestChild = r.message;
                console.log('latestChild', latestChild);

                // Extract account numbers from the response
                const childAccountNumbers = latestChild.map(child => parseInt(child.account_number, 10));

                // Find the maximum child account number and increment it by 1
                let nextParentNumber = Math.max(...childAccountNumbers) + 50;
                
                // Pad the number to the required length
                const paddedNumber = String(nextParentNumber).padStart(4, '0');;
                
                frm.set_value('account_number', paddedNumber);
            }
        }
    });
}

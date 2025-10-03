import { WebsiteSale } from '@website_sale/js/website_sale';

WebsiteSale.include({
    _updateRootProduct($form, productId, productTemplateId) {
        this._super(...arguments);
        const $employeeSelect = $form.find('select[name="employee_id"]');
        if ($employeeSelect.length) {
            const val = $employeeSelect.val();
            if (val) {
                this.rootProduct.employee_id = parseInt(val);
            } else {
                delete this.rootProduct.employee_id;
            }
        }
    },

    _getAdditionalRpcParams() {
        const params = this._super(...arguments) || {};
        if (this.rootProduct && this.rootProduct.employee_id) {
            params.employee_id = this.rootProduct.employee_id;
        }
        return params;
    },
});

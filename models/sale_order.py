from odoo import models
from odoo.http import request

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    def _cart_update(
        self,
        product_id=None,
        line_id=None,
        add_qty=0.0,
        set_qty=0.0,
        **kwargs,
    ):
        res = super()._cart_update(
            product_id=product_id,
            line_id=line_id,
            add_qty=add_qty,
            set_qty=set_qty,
            **kwargs,
        )

        employee_id = kwargs.get('employee_id')
        if not employee_id:
            try:
                payload = getattr(request, 'jsonrequest', None) or {}
                employee_id = (payload or {}).get('employee_id')
            except Exception:
                employee_id = None

        if not employee_id:
            return res

        try:
            employee_id = int(employee_id)
        except Exception:
            return res

        line = None
        if isinstance(res, dict):
            if res.get('line_id'):
                line = self.env['sale.order.line'].browse(res['line_id'])
            elif res.get('line_ids'):
                ids = res['line_ids'] or []
                line = self.env['sale.order.line'].browse(ids[0]) if ids else None

        if line and line.exists() and line.employee_id.id != employee_id:
            line.write({'employee_id': employee_id})

        return res

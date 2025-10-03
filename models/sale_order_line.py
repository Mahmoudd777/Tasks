from odoo import models, fields


class SaleOrderLine(models.Model):

    _inherit = 'sale.order.line'

    employee_id = fields.Many2one(
        'hr.employee',
        string='Employee',
        help='Employee selected on the product page for this order line.',
    )
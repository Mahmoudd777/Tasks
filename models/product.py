from odoo import models, fields


class ProductTemplate(models.Model):

    _inherit = 'product.template'

    employee_ids = fields.Many2many(
        'hr.employee',
        'product_employee_rel',
        'product_id',
        'employee_id',
        string='Employees',
        help='Employees that can be associated with this product on the website.',
    )
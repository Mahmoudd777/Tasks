{
    'name': 'Product Employee Selection',
    'version': '1.0',
    'depends': ['product', 'hr', 'sale', 'website', 'website_sale'],
    'data': [
        'views/product_template_view.xml',
        'views/sale_order_form_view.xml',
        'views/templates.xml',
    ],
    'assets': {

        'web.assets_frontend': [
            'employee_selection/static/src/js/website_sale_employee.js',
        ],
    },
}
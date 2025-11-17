# -*- coding: utf-8 -*-
{
    'name': "vit_basic_website",

    'summary': "Short (1 phrase/line) summary of the module's purpose",

    'description': """
Long description of module's purpose
    """,

    'author': "My Company",
    'website': "https://www.yourcompany.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/xerpium/odoo/blob/15.0/xerpium/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base','website'],

    # always loaded
    'data': [
        # 'security/ir.model.access.csv',
        'views/views.xml',
        'views/templates.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'vit_website_tabulator/static/src/js/tabulator.min.js',
            'vit_website_tabulator/static/src/js/tabulator_grid.js',
            'vit_website_tabulator/static/src/css/tabulator.min.css',
        ],
    },    
}


{
    'name': 'Base Customizations',
    'version': '18.0.1.0.0',
    'summary': 'Extracted custom changes from Odoo base module',
    'description': """
        This module contains all custom modifications originally made
        directly inside Odoo's base module. This ensures migration safety
        and clean separation of custom logic.
    """,
    'author': 'Your Company',
    'website': 'https://yourcompany.com',
    'category': 'Customization',
    'depends': ['base'],
    'data': [
        "data/res.partner.noclist.csv",
        "security/ir.model.access.csv",
        "views/res_partner_views.xml",
    ],
    'assets': {},
    'installable': True,
    'auto_install': False,
    'application': False,
}

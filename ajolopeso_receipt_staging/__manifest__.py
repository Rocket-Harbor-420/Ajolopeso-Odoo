{
    'name': 'EVM Receipt Review',
    'version': '18.0.0.1.0',
    'summary': 'Review verified EVM receipt CSV files before accounting reconciliation',
    'author': 'José Roberto de la Vega Arvizu',
    'support': 'harboristhelaw@outlook.com',
    'license': 'Other OSI approved licence',
    'depends': ['base'],
    'data': ['security/ir.model.access.csv', 'views/receipt_views.xml'],
    'installable': True,
    'application': True,
}

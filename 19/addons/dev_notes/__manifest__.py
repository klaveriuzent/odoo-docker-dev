{
    "name": "Dev Notes",
    "summary": "Small example module: a model, views, access rules, and tests",
    "version": "19.0.1.0.0",
    "author": "Jefry Chiedi",
    "website": "https://github.com/klaveriuzent/odoo-docker-dev",
    "category": "Productivity",
    "license": "LGPL-3",
    "depends": ["base"],
    "data": [
        "security/ir.model.access.csv",
        "security/dev_note_rules.xml",
        "views/dev_note_views.xml",
    ],
    "application": True,
}

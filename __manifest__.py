{
    'name': 'Union Room Theme',
    'version': '19.0.1.0.1',
    'category': 'Theme/Services',
    'summary': "Website theme for unions hosted on Union Room",
    'description': """
Union Room's website theme: one look for every union's site on
SLUG.unionroom.org. Evergreen, marigold and paper; Archivo headings and
Source Sans 3 text; a doorway logo with three people gathered in it.
The homepage is written for any union and shows the union's own name
(its company name); nothing in it names a particular union or employer.
    """,
    'author': 'Meskis Works',
    'website': 'https://meskis.net',
    'license': 'LGPL-3',
    'depends': ['website'],
    'data': [
        'views/templates.xml',
        'views/homepage.xml',
    ],
    'images': [
        'static/description/icon.png',
    ],
    'assets': {
        'web._assets_primary_variables': [
            'theme_unionroom/static/src/scss/primary_variables.scss',
        ],
        'web.assets_frontend': [
            'theme_unionroom/static/src/scss/theme.scss',
        ],
    },
    'installable': True,
    'application': False,
}

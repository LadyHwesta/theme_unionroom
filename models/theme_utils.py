import base64

from odoo import models
from odoo.tools import file_open


class ThemeUtils(models.AbstractModel):
    _inherit = 'theme.utils'

    def _theme_unionroom_post_copy(self, mod):
        """On the website the theme is installed on: the Union Room logo and
        favicon. Both can be changed afterwards in the website's settings."""
        website = self.env['website'].get_current_website()
        with file_open('theme_unionroom/static/src/img/logo.png', 'rb') as f:
            website.logo = base64.b64encode(f.read())
        with file_open('theme_unionroom/static/src/img/favicon.ico', 'rb') as f:
            website.favicon = base64.b64encode(f.read())

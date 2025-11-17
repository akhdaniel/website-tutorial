# -*- coding: utf-8 -*-
from odoo import http


class VitBasicWebsite(http.Controller):
    @http.route('/vit_website_hello/index', auth='public', website=True)
    def index(self, **kw):
        return http.request.render('vit_website_hello.hello_page', {})


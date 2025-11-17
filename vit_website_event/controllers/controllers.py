# -*- coding: utf-8 -*-
from odoo import http


class VitBasicWebsite(http.Controller):
    @http.route('/vit_website_event/index', auth='public', website=True)
    def index(self, **kw):
        events = http.request.env['event.event'].sudo().search([], limit=5)
        return http.request.render('vit_website_event.event_page', {'events': events})

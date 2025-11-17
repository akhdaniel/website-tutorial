from odoo import http
from odoo.http import request
import json

class TabulatorController(http.Controller):

    @http.route('/tabulator/grid', type='http', auth='public', website=True)
    def tabulator_page(self):
        return request.render('vit_website_tabulator.tabulator_template')

    @http.route('/tabulator/grid/data', type='http', auth='public')
    def tabulator_data(self):
        partners = request.env['res.partner'].sudo().search([], limit=50)
        data = []
        for p in partners:
            data.append({
                'name': p.name,
                'email': p.email,
                'phone': p.phone,
                'city': p.city,
                'company': p.company_name,
            })
        return json.dumps(data)

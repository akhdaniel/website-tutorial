from odoo import http
from odoo.http import request
import json

class GoogleMapsController(http.Controller):

    @http.route('/maps/partners', type='http', auth='public', website=True)
    def show_map(self):
        return request.render('vit_website_gmaps.maps_template')

    @http.route('/maps/partners/data', type='http', auth='public')
    def get_partner_data(self):
        partners = request.env['res.partner'].sudo().search([('partner_latitude', '!=', False), ('partner_longitude', '!=', False)], limit=50)
        return json.dumps([
            {
                'name': p.name,
                'lat': p.partner_latitude,
                'lng': p.partner_longitude,
                'city': p.city or ''
            }
            for p in partners   
        ])

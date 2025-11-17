from odoo import http
from odoo.http import request

class MyProductController(http.Controller):
    @http.route('/my-products', type='http', auth='public', website=True)
    def show_products(self, **kw):
        # Mengambil semua produk aktif 
        products = request.env['product.template'].sudo().search([('active', '=', True)])
        return request.render('vit_website_product.product_page', {
            'products': products
        })
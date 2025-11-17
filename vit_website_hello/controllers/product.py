from odoo import http
from odoo.http import request

class MyProductController(http.Controller):
    @http.route('/my-products', type='http', auth='public', website=True)
    def show_products(self, **kw):
        # Mengambil semua produk aktif 
        products = request.env['product.template'].search([('active', '=', True)])
        return request.render('vit_website_hello.product_page', {
            'products': products
        })
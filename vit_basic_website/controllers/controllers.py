# -*- coding: utf-8 -*-
# from odoo import http


# class VitBasicWebsite(http.Controller):
#     @http.route('/vit_basic_website/vit_basic_website', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/vit_basic_website/vit_basic_website/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('vit_basic_website.listing', {
#             'root': '/vit_basic_website/vit_basic_website',
#             'objects': http.request.env['vit_basic_website.vit_basic_website'].search([]),
#         })

#     @http.route('/vit_basic_website/vit_basic_website/objects/<model("vit_basic_website.vit_basic_website"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('vit_basic_website.object', {
#             'object': obj
#         })


# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request
import json

class WebsiteController(http.Controller):

    @http.route('/contact-form', type='http', auth="public", methods=['GET'], website=True)
    def contact_form(self,):
        return request.render('vit_website_parameters.contact_form')        

    @http.route('/contact-us', type='http', auth="public", methods=['POST'], csrf=False,  website=True)
    def contact_form_process(self, **post):
        name = post.get('name')
        email = post.get('email')
        message = post.get('message')
        # Simpan ke model atau proses
        return request.render('vit_website_parameters.thank_you_page')
    


    @http.route('/contact-form-ajax', type='http', auth="public", methods=['GET'],  website=True)
    def contact_form_ajax(self,):
        return request.render('vit_website_parameters.contact_form_ajax')        

    @http.route('/api/send-message', type='json',  auth='user', )
    def submit_contact_ajax(self, **kwargs):
        data = request.get_json_data()   # ← new Odoo 18 method
        print(data.get('email'))
        print(data.get('name'))
        print(data.get('message'))
        return "Pesan berhasil dikirim!"

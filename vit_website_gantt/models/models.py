from odoo import models, fields

class WebsiteTask(models.Model):
    _name = 'website.task'
    _description = 'Website Task'

    name = fields.Char(required=True)
    start_date = fields.Date(required=True)
    duration = fields.Integer(required=True)
    parent_id = fields.Many2one('website.task', string='Parent Task')
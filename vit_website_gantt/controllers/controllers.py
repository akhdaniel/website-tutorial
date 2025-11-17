from odoo import http
from odoo.http import request
import json

class GanttChartController(http.Controller):

    @http.route('/gantt/chart', type='http', auth='public', website=True)
    def gantt_chart(self):
        return request.render('vit_website_gantt.gantt_template')

    @http.route('/gantt/chart/data', type='http', auth='public')
    def gantt_data(self):
        tasks = request.env['website.task'].sudo().search([])
        data = []
        for task in tasks:
            data.append({
                "id": task.id,
                "text": task.name,
                "start_date": task.start_date.strftime('%d-%m-%Y'),
                "duration": task.duration,
                "parent": task.parent_id.id or 0,
            })
        return json.dumps({
            "data": data,
            "links": []  # Anda bisa tambahkan dependency antar tugas jika mau
        })

from odoo import models, fields, api

class EmployeeRequestType(models.Model):
    _name = 'hr.employee.request.type'

    name = fields.Char(required=True)
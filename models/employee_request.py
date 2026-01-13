from odoo import models, fields, api

class EmployeeRequest(models.Model):
    _name = 'hr.employee.request'
    _rec_name = 'title'

    title = fields.Char(required=True)
    employee_id = fields.Many2one('hr.employee', required=True, string="Employee Name")
    request_type_id = fields.Many2one('hr.employee.request.type', requeired=True, string="Request Type")
    request_about = fields.Char(required=True)
    request_date = fields.Date(required=True)
    priority = fields.Selection([
        ('low', 'Low'),
        ('mid', 'Medium'),
        ('heigh', 'Heigh'),
    ], default="low")
    state = fields.Selection([
        ('draft', 'Draft'),
        ('reviewing', 'Reviewing'),
        ('approved', 'Approved'),
        ('done', 'Done'),
        ('rejected', 'Rejected'),
    ], default="draft")
    done_date = fields.Date(compute="_compute_done_date", readonly=True)
    description = fields.Text()

    @api.depends('state')
    def _compute_done_date(self):
        for rec in self:
            if rec.state == 'done':
                rec.done_date = fields.Date.today()
            else:
                rec.done_date = False

    def change_state(self):
        state = self.env.context.get('state')
        for rec in self:
            rec.state = state
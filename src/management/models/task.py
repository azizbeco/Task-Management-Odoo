
from odoo import models,fields,api

class Task(models.Model):
    _name = "m.task"
    _description = "Task"

    project_id = fields.Many2one("m.project",string="Loyiha",required=True)

    name = fields.Char(string="Task Nomi",required=True)

    assignee_id = fields.Many2one(
        "res.users",
        string="Topshiriqga masul shaxs",
        default=lambda self: self.env.user,
    )

    status = fields.Selection([
        ("todo","To Do"),
        ("inprogress","In Progress"),
        ("ready","Ready"),
        ("readyfortest","Ready for test"),
        ("done","Done"),
    ], default='todo', group_expand="_read_group_state")

    @api.model
    def _read_group_state(self, values, domain):
        return ['todo', 'inprogress', 'ready','readyfortest','done']
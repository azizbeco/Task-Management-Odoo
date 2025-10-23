

from odoo import models,fields

class Project(models.Model):
    _name = "m.project"
    _description = "Project"

    name = fields.Char(string="Loyiha nomi",required=True)

    task_ids = fields.One2many("m.task","project_id")

    responsible_id = fields.Many2one(
        "res.users",
        string="Masul Shaxs",
        default=lambda self: self.env.user,
    )

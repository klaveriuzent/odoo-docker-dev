from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class DevNote(models.Model):
    _name = "dev.note"
    _description = "Development Note"
    _order = "is_done, due_date, id desc"

    name = fields.Char(string="Title", required=True)
    description = fields.Text()
    user_id = fields.Many2one(
        "res.users",
        string="Owner",
        required=True,
        default=lambda self: self.env.user,
    )
    due_date = fields.Date()
    is_done = fields.Boolean(string="Done", copy=False)
    is_overdue = fields.Boolean(string="Overdue", compute="_compute_is_overdue")

    @api.depends("due_date", "is_done")
    def _compute_is_overdue(self):
        today = fields.Date.context_today(self)
        for note in self:
            note.is_overdue = bool(
                note.due_date and note.due_date < today and not note.is_done
            )

    @api.constrains("name")
    def _check_name(self):
        for note in self:
            if not note.name.strip():
                raise ValidationError(_("The title cannot be blank."))

    def action_toggle_done(self):
        for note in self:
            note.is_done = not note.is_done

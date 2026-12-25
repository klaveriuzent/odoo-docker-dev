from datetime import timedelta

from odoo import fields
from odoo.exceptions import AccessError, ValidationError
from odoo.tests import TransactionCase, new_test_user, tagged


@tagged("post_install", "-at_install")
class TestDevNote(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.alice = new_test_user(cls.env, login="note_alice", groups="base.group_user")
        cls.bob = new_test_user(cls.env, login="note_bob", groups="base.group_user")
        cls.admin = new_test_user(cls.env, login="note_admin", groups="base.group_system")
        cls.note = cls.env["dev.note"].with_user(cls.alice).create({"name": "Read the docs"})

    def test_owner_is_the_creator(self):
        self.assertEqual(self.note.user_id, self.alice)

    def test_blank_title_is_rejected(self):
        with self.assertRaises(ValidationError):
            self.note.name = "   "

    def test_overdue_only_while_open(self):
        today = fields.Date.context_today(self.note)
        self.note.due_date = today
        self.assertFalse(self.note.is_overdue)
        self.note.due_date = today - timedelta(days=1)
        self.assertTrue(self.note.is_overdue)
        self.note.action_toggle_done()
        self.assertTrue(self.note.is_done)
        self.assertFalse(self.note.is_overdue)

    def test_users_cannot_open_notes_of_others(self):
        notes = self.env["dev.note"]
        self.assertFalse(notes.with_user(self.bob).search([("id", "=", self.note.id)]))
        with self.assertRaises(AccessError):
            self.note.with_user(self.bob).write({"name": "Changed"})

    def test_administrators_see_all_notes(self):
        found = self.env["dev.note"].with_user(self.admin).search([("id", "=", self.note.id)])
        self.assertEqual(found, self.note)

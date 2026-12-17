
from odoo import api, fields, models


class ResPartner(models.Model):
    _inherit = "res.partner"

    document_page_ids = fields.One2many(
        comodel_name="document.page",
        inverse_name="partner_id",
        string="Document Pages",
        domain=[("type", "=", "content")],
    )
    document_page_count = fields.Integer(compute="_compute_document_page_count")

    @api.depends("document_page_ids")
    def _compute_document_page_count(self):
        for rec in self:
            rec.document_page_count = len(rec.document_page_ids)

    def action_document_page_partner(self):
        self.ensure_one()
        action = self.env["ir.actions.actions"]._for_xml_id(
            "document_page_partner.action_document_page_partner"
        )
        action["domain"] = [
            ("type", "=", "content"),
            ("partner_id", "=", self.id),
        ]
        action["context"] = {
            "default_type": "content",
            "default_partner_id": self.id,
        }
        return action
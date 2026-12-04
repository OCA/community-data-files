# Copyright 2019 Iryna Vyshnevska (Camptocamp)
# Copyright 2021 Opener B.V. <stefan@opener.amsterdam>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl)
from odoo import api, fields, models

from .common import category_points_factor_map, un_number_points_factor_map


class ProductProduct(models.Model):
    _inherit = "product.product"

    is_dangerous = fields.Boolean(
        help="This product belongs to a dangerous class",
        compute="_compute_is_dangerous",
        inverse="_inverse_is_dangerous",
        store=True,
        readonly=False,
    )
    adr_goods_id = fields.Many2one("adr.goods", "Dangerous Goods")
    adr_class_id = fields.Many2one(
        "adr.class",
        related="adr_goods_id.class_id",
    )
    adr_classification_code = fields.Char(
        related="adr_goods_id.classification_code",
    )
    adr_label_ids = fields.Many2many(
        "adr.label",
        related="adr_goods_id.label_ids",
    )
    adr_limited_quantity = fields.Float(
        related="adr_goods_id.limited_quantity",
    )
    adr_limited_quantity_uom_id = fields.Many2one(
        related="adr_goods_id.limited_quantity_uom_id",
    )
    adr_packing_instruction_ids = fields.Many2many(
        "adr.packing.instruction",
        related="adr_goods_id.packing_instruction_ids",
    )
    adr_transport_category = fields.Selection(
        related="adr_goods_id.transport_category",
    )
    adr_tunnel_restriction_code = fields.Selection(
        related="adr_goods_id.tunnel_restriction_code",
    )
    adr_factor = fields.Integer(
        compute="_compute_adr_factor", store=True, readonly=False, precompute=True
    )

    @api.depends("adr_goods_id")
    def _compute_adr_factor(self):
        for product in self:
            if product.adr_goods_id:
                product.adr_factor = un_number_points_factor_map.get(
                    product.adr_goods_id.un_number,
                    category_points_factor_map.get(
                        product.adr_goods_id.transport_category, 0
                    ),
                )
            else:
                product.adr_factor = 0

    @api.depends("adr_goods_id")
    def _compute_is_dangerous(self):
        for product in self:
            product.is_dangerous = bool(product.adr_goods_id)

    def _inverse_is_dangerous(self):
        for product in self:
            if not product.is_dangerous:
                product.adr_goods_id = False

    @api.model_create_multi
    def create(self, vals_list):
        """Propagate the template's adr settings when creating variants"""
        for vals in vals_list:
            if (
                "product_tmpl_id" in vals
                and "adr_goods_id" not in vals
                and "is_dangerous" not in vals
            ):
                template = self.env["product.template"].browse(vals["product_tmpl_id"])
                vals.update(
                    {
                        "adr_goods_id": template.adr_goods_id.id,
                        "is_dangerous": template.is_dangerous,
                    }
                )
        return super().create(vals_list)

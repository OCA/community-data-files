from odoo import models


class ProductLabelLayout(models.TransientModel):
    _inherit = "product.label.layout"

    def _prepare_label_values(
        self, product, barcode_value, copies, packaging, secondary_text=""
    ):
        values = super()._prepare_label_values(
            product, barcode_value, copies, packaging, secondary_text
        )
        values["allergens"] = [a._prepare_label_values() for a in product.allergen_ids]
        return values

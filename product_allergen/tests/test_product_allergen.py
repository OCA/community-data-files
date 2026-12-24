# Copyright 2026 Tecnativa - Víctor Martínez
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo import Command
from odoo.tests import tagged

from odoo.addons.product.tests.common import ProductCommon


@tagged("post_install", "-at_install")
class TestProductAllergen(ProductCommon):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.allergen_gluten = cls.env.ref("product_allergen.allergen_gluten")
        cls.product.write({"allergen_ids": [Command.set(cls.allergen_gluten.ids)]})

    def test_allergen_product_label(self):
        key = "product_allergen.show_allergens_on_product_labels"
        icp = self.env["ir.config_parameter"].sudo()
        icp.set_bool(key, False)
        wizard = self.env["product.label.layout"].create(
            {
                "product_ids": [Command.set(self.product.ids)],
                "print_format": "4x7",
                "barcode_format": "barcode",
            }
        )
        report_xml_id, data = wizard._prepare_report_data()
        self.assertIn("allergens", data["labels"][0])
        report_xml_id, data = wizard._prepare_report_data()
        report = self.env.ref(report_xml_id)
        rendered, _report_type = self.env["ir.actions.report"]._render_qweb_html(
            report.report_name,
            [],
            data=data,
        )
        self.assertNotIn(self.allergen_gluten.name, str(rendered))
        # Change to visible and render again
        icp.set_bool(key, True)
        rendered, _report_type = self.env["ir.actions.report"]._render_qweb_html(
            report.report_name,
            [],
            data=data,
        )
        self.assertIn(self.allergen_gluten.name, str(rendered))

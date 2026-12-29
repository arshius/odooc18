from odoo import fields, models

class ProductAttributeValue(models.Model):
    _inherit = "product.attribute.value"

    exclude_attribute_value_ids = fields.Many2many(
        comodel_name="product.attribute.value",
        relation="product_attribute_value_global_exclusion_rel",
        column1="src_value_id",
        column2="dest_value_id",
        string="Exclude for Attribute Values",
        domain="[('attribute_id', '!=', attribute_id)]",
        help="Global exclusions: whenever both attributes exist on a product template, "
             "this value will automatically be excluded for the selected attribute values.",
    )

    def write(self, vals):
        res = super().write(vals)
        if "exclude_attribute_value_ids" in vals:
            tmpls = self.env["product.template"].search([
                ("attribute_line_ids.value_ids", "in", self.ids),
            ])
            tmpls._sync_global_attribute_exclusions()
        return res


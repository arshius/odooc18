from odoo import api, fields, models


class ProductAttribute(models.Model):
    _inherit = "product.attribute"

    product_tag_ids = fields.Many2many(
        comodel_name="product.tag",
        string="Variant Product Tags",
        help="Tags automatically applied to any product variant using this attribute.",
    )


class ProductAttributeValue(models.Model):
    _inherit = "product.attribute.value"

    product_tag_ids = fields.Many2many(
        comodel_name="product.tag",
        string="Variant Product Tags",
        help="Tags automatically applied to product variants using this specific attribute value.",
    )


class ProductProduct(models.Model):
    _inherit = "product.product"

    @api.model_create_multi
    def create(self, vals_list):
        variants = super().create(vals_list)
        variants._sync_attribute_tags()
        return variants

    def write(self, vals):
        res = super().write(vals)
        if "product_template_attribute_value_ids" in vals:
            self._sync_attribute_tags()
        return res

    def _sync_attribute_tags(self):
        for variant in self:
            ptavs = variant.product_template_attribute_value_ids
            tags = (
                ptavs.mapped("attribute_id.product_tag_ids")
                | ptavs.mapped("product_attribute_value_id.product_tag_ids")
            )
            if tags:
                variant.additional_product_tag_ids |= tags

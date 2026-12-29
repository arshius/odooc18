from odoo import api, fields, models

class PricelistItem(models.Model):
    _inherit = "product.pricelist.item"

    product_tag_ids = fields.Many2many(
        comodel_name="product.tag",
        string="Product Tag",
        ondelete="cascade",
        help="Optional: restrict this pricelist rule to products/variants carrying all selected tags.",
    )

    price_per_kg = fields.Float(
        string="Price per kg",
        digits="Product Price",
    )

    @api.depends("applied_on", "categ_id", "product_tmpl_id", "product_id", "product_tag_ids")
    def _compute_name(self):
        super()._compute_name()
        for item in self:
            if item.product_tag_ids and item.applied_on in ("3_global", "2_product_category"):
                tags_label = ", ".join(item.product_tag_ids.mapped("name"))
                item.name = f"{item.name} [{tags_label}]"

    def _is_applicable_for(self, product, qty_in_product_uom):
        res = super()._is_applicable_for(product, qty_in_product_uom)
        if res and self.product_tag_ids and self.applied_on in ("3_global", "2_product_category"):
            product_tags = (
                product.all_product_tag_ids
                if product._name == "product.product"
                else product.product_tag_ids
            )
            return self.product_tag_ids <= product_tags
        return res

    def _compute_price(self, product, quantity, uom, date, currency=None):
        if self.price_per_kg and product.weight:
            price = product.weight * self.price_per_kg
            if currency and self.currency_id != currency:
                price = self.currency_id._convert(
                    price, currency, self.env.company, date, round=False
                )
            if uom and product.uom_id != uom:
                price = product.uom_id._compute_price(price, uom)
            return price
        return super()._compute_price(product, quantity, uom, date, currency=currency)


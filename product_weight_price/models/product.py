from odoo import api, fields, models
from odoo.osv import expression


class ProductTemplate(models.Model):
    _inherit = "product.template"

    price_per_kg = fields.Float(
        string="Price per kg",
        digits="Product Price",
        help="Price per kilogram, only fill this if product UOM is not weight but the price is calculated from weight",
    )

    @api.onchange("price_per_kg", "weight")
    def _onchange_weight_price(self):
        for tmpl in self:
            if tmpl.price_per_kg:
                tmpl.list_price = tmpl.weight * tmpl.price_per_kg

    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        records._recompute_weight_price()
        return records

    def write(self, vals):
        res = super().write(vals)
        if "weight" in vals and vals["weight"]:
            for tmpl in self:
                zero_weight_variants = tmpl.product_variant_ids.filtered(lambda v: not v.weight)
                if zero_weight_variants:
                    zero_weight_variants.write({"weight": vals["weight"]})
        if "price_per_kg" in vals or "weight" in vals:
            self._recompute_weight_price()
        return res

    def _recompute_weight_price(self):
        for tmpl in self:
            if tmpl.price_per_kg:
                tmpl.list_price = tmpl.weight * tmpl.price_per_kg

    def _get_matching_pricelist_items(self):
        self.ensure_one()
        all_items = self.env["product.pricelist.item"].search([
            "|",
            ("pricelist_id.company_id", "=", False),
            ("pricelist_id.company_id", "=", self.company_id.id or self.env.company.id),
        ])
        variants = self.product_variant_ids
        if variants:
            return all_items.filtered(
                lambda item: any(item._is_applicable_for(v, 1.0) for v in variants)
            )
        parent_categs = self.env["product.category"].search([("id", "parent_of", self.categ_id.id)])
        return all_items.filtered(
            lambda item: (
                item.applied_on == "3_global"
                or (item.applied_on == "1_product" and item.product_tmpl_id == self)
                or (item.applied_on == "2_product_category" and item.categ_id in parent_categs)
            )
            and (not item.product_tag_ids or item.product_tag_ids <= self.product_tag_ids)
        )

    @api.depends("categ_id", "product_tag_ids", "product_variant_ids.all_product_tag_ids")
    def _compute_item_count(self):
        for tmpl in self:
            tmpl.pricelist_item_count = len(tmpl._get_matching_pricelist_items())


    def open_pricelist_rules(self):
        action = super().open_pricelist_rules()
        self.ensure_one()
        action["domain"] = [("id", "in", self._get_matching_pricelist_items().ids)]
        action["context"].pop("search_default_visible", None)
        return action


class ProductProduct(models.Model):
    _inherit = "product.product"

    price_per_kg = fields.Float(
        string="Price per kg",
        digits="Product Price",
        help="Price per kilogram, only fill this if product UOM is not weight but the price is calculated from weight",
    )

    @api.onchange("price_per_kg", "weight")
    def _onchange_weight_price(self):
        for variant in self:
            if variant.price_per_kg:
                variant.lst_price = variant.weight * variant.price_per_kg

    @api.model_create_multi
    def create(self, vals_list):
        tmpl_ids = {vals["product_tmpl_id"] for vals in vals_list if vals.get("product_tmpl_id")}
        tmpls = {
                tmpl.id: tmpl
                for tmpl in self.env["product.template"].browse(list(tmpl_ids))
        }
        for vals in vals_list:
            tmpl = tmpls.get(vals.get("product_tmpl_id"))
            if tmpl:
                if not vals.get("weight"):
                    fallback_weight = tmpl.weight or next (
                        (v.weight for v in tmpl.product_variant_ids if v.weight),
                        0.0,
                    )
                    if fallback_weight:
                        vals["weight"] = fallback_weight
                if "price_per_kg" not in vals and tmpl.price_per_kg:
                    vals["price_per_kg"] = tmpl.price_per_kg
        records = super().create(vals_list)
        records._recompute_weight_price()
        return records

    def write(self, vals):
        res = super().write(vals)
        if "price_per_kg" in vals or "weight" in vals:
            self._recompute_weight_price()
        return res

    def _recompute_weight_price(self):
        for variant in self:
            if variant.price_per_kg:
                variant.lst_price = variant.weight * variant.price_per_kg

    def _get_matching_pricelist_items(self):
        self.ensure_one()
        all_items = self.env["product.pricelist.item"].search([
            "|",
            ("pricelist_id.company_id", "=", False),
            ("pricelist_id.company_id", "=", self.company_id.id or self.env.company.id),
        ])
        return all_items.filtered(lambda item: item._is_applicable_for(self, 1.0))

    @api.depends("categ_id", "all_product_tag_ids")
    def _compute_variant_item_count(self):
        for variant in self:
            variant.pricelist_item_count = len(variant._get_matching_pricelist_items())

    def open_pricelist_rules(self):
        action = super().open_pricelist_rules()
        self.ensure_one()
        action["domain"] = [("id", "in", self._get_matching_pricelist_items().ids)]
        action["context"].pop("search_default_visible", None)
        return action


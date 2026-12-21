from odoo import api, models

class ProductProduct(models.Model):
    _inherit = "product.product"

    @api.model_create_multi
    def create(self, vals_list):
        missing_tmpl_ids = {
            vals["product_tmpl_id"]
            for vals in vals_list
            if not vals.get("name") and vals.get("product_tmpl_id")
        }
        if missing_tmpl_ids:
            tmpl_names = {
                tmpl.id: tmpl.name
                for tmpl in self.env["product.template"].browse(list(missing_tmpl_ids))
            }
            for vals in vals_list:
                if not vals.get("name") and vals.get("product_tmpl_id"):
                    vals["name"] = tmpl_names.get(vals["product_tmpl_id"], "")
        return super().create(vals_list)


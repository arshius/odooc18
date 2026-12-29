from odoo import api, models

class ProductTemplate(models.Model):
    _inherit = "product.template"

    @api.model_create_multi
    def create(self, vals_list):
        tmpls = super().create(vals_list)
        tmpls._sync_global_attribute_exclusions()
        return tmpls

    def write(self, vals):
        res = super().write(vals)
        if "attribute_line_ids" in vals:
            self._sync_global_attribute_exclusions()
        return res

    def copy(self, default=None):
        new_tmpls = super().copy(default=default)
        for old_tmpl, new_tmpl in zip(self, new_tmpls):
            old_ptavs = old_tmpl.attribute_line_ids.product_template_value_ids
            new_ptav_map = {
                (ptav.attribute_id.id, ptav.product_attribute_value_id.id): ptav
                for ptav in new_tmpl.attribute_line_ids.product_template_value_ids
            }
            for old_ptav in old_ptavs:
                new_ptav = new_ptav_map.get(
                    (old_ptav.attribute_id.id, old_ptav.product_attribute_value_id.id)
                )
                if new_ptav and old_ptav.price_extra:
                    new_ptav.price_extra = old_ptav.price_extra
        new_tmpls._sync_global_attribute_exclusions()
        return new_tmpls

    def _sync_global_attribute_exclusions(self):
        Exclusion = self.env["product.template.attribute.exclusion"]
        for tmpl in self:
            ptavs = tmpl.attribute_line_ids.product_template_value_ids
            if not ptavs:
                continue

            pav_to_ptav = {ptav.product_attribute_value_id.id: ptav for ptav in ptavs}

            for ptav in ptavs:
                global_excl_pavs = ptav.product_attribute_value_id.exclude_attribute_value_ids
                if not global_excl_pavs:
                    continue

                matching_ptavs = self.env["product.template.attribute.value"]
                for pav_id in global_excl_pavs.ids:
                    if pav_id in pav_to_ptav:
                        matching_ptavs |= pav_to_ptav[pav_id]

                existing = ptav.exclude_for.filtered(lambda e: e.product_tmpl_id == tmpl)
                if matching_ptavs:
                    if existing:
                        existing[0].value_ids = [(6, 0, matching_ptavs.ids)]
                    else:
                        Exclusion.create({
                            "product_template_attribute_value_id": ptav.id,
                            "product_tmpl_id": tmpl.id,
                            "value_ids": [(6, 0, matching_ptavs.ids)],
                        })
                elif existing:
                    existing.unlink()


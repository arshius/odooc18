from odoo import models


class ResCompany(models.Model):
    _inherit = "res.company"

    def _get_scss_template(self, values=None):
        if values is None:
            values = self._scss_get_sanitized_values()

        color_scheme = []

        navbar_scheme = []
        if color_navbar_bg := values.get("color_navbar_bg"):
            navbar_scheme.append(f"""
            --NavBar-entry-backgroundColor: {color_navbar_bg};
            """)

        if color_navbar_border_bottom := values.get("color_navbar_border_bottom"):
            navbar_scheme.append(f"""
            --app-navbar-border-bottom-color: 1px solid {color_navbar_border_bottom};
            """)

        if color_navbar_text := values.get("color_navbar_text"):
            navbar_scheme.append(f"""
            --NavBar-entry-color: {color_navbar_text};
            --NavBar-entry-color--hover: #fff;
            """)

        if color_navbar_bg_hover := values.get("color_navbar_bg_hover"):
            navbar_scheme. append(f"""
            --NavBar-entry-backgroundColor--hover: {color_navbar_bg_hover};
            """)

        link_scheme = []
        if color_link_text := values.get("color_link_text"):
            link_scheme.append(f"""
            --app-link-text-color: {color_link_text};
            """)

        if color_link_text_hover := values.get("color_link_text_hover"):
            link_scheme.append(f"""
            --app-link-text-color-hover: {color_link_text_hover};
            """)

        button_scheme = []
        if color_button_bg := values.get("color_button_bg"):
            button_scheme.append(f"""
            --app-button-bg-color: {color_button_bg};
            """)

        if color_button_text := values.get("color_button_text"):
            button_scheme.append(f"""
            --app-button-text-color: {color_button_text};
            """)

        if color_button_bg_hover := values.get("color_button_bg_hover"):
            button_scheme.append(f"""
            --app-button-bg-color-hover: {color_button_bg_hover};
            """)

        submenu_scheme = []
        if color_submenu_text := values.get("color_submenu_text"):
            submenu_scheme.append(f"""
            --app-submenu-text-color: {color_submenu_text};
            """)

        color_scheme.append(f"""
        :root {{
        """)
        color_scheme.extend(navbar_scheme)
        color_scheme.extend(link_scheme)
        color_scheme.extend(button_scheme)
        color_scheme.extend(submenu_scheme)
        color_scheme.append(f"""
        }}
        """)
        if navbar_scheme:
            color_scheme.append(f"""
            .o_main_navbar {{
            """)
            if color_navbar_bg:
                color_scheme.append(f"""
                background-color: var(--NavBar-entry-backgroundColor);
                """)
            if color_navbar_border_bottom:
                color_scheme.append(f"""
                border-bottom: var(--app-navbar-border-bottom-color);
                """)
            if color_navbar_text:
                color_scheme.append(f"""
                color: var(--NavBar-entry-color);
                """)
            if color_navbar_bg_hover:
                color_scheme.append(f"""
                .show {{
                    .dropdown-toggle {{
                        background-color: var(--NavBar-entry-backgroundColor--hover);
                    }}
                }}
                """)

            color_scheme.append(f"""
            }}

            .o_main_navbar {{
                .o_nav_entry,
                .o_menu_systray .dropdown-toggle,
                .o_menu_brand,
                .o_grid_apps_menu__button,
                .o_navbar_breadcrumbs,
                .o_navbar_breadcrumbs .btn {{
            """)
            if color_navbar_bg:
                color_scheme.append(f"""
                    background-color: var(--NavBar-entry-backgroundColor);
                """)
            if color_navbar_text:
                color_scheme.append(f"""
                    color: var(--NavBar-entry-color);
                """)
            if color_navbar_border_bottom:
                color_scheme.append(f"""
                    border-bottom: var(--app-navbar-border-bottom-color);
                """)
            if color_navbar_bg_hover:
                color_scheme.append(f"""
                    &:hover, &:focus, &:active, &:focus:active {{
                        color: var(--NavBar-entry-color--hover);
                    }}
                }}
            }}

            $glowing-filter: drop-shadow(0 0 2px rgba(255, 255, 255, 0.8)) drop-shadow(0 0 8px var(--NavBar-entry-backgroundColor--hover)) !important;

            .o_main_navbar {{
                .o_menu_systray .dropdown-toggle {{
                    &:hover, &:focus, &:active, &:focus:active {{
                        &::after, i, img, span {{
                            filter: $glowing-filter;
                        }}
                    }}
                }}
                .o_navbar_breadcrumbs {{
                    &:hover, &:focus, &:active, &:focus:active {{
                        i, span {{
                            filter: $glowing-filter;
                        }}
                    }}
                }}
                .o_mobile_menu_toggle {{
                    &:hover, &:focus, &:active, &:focus:active {{
                        i, img {{
                            filter: $glowing-filter;
                        }}
                    }}
                }}
                .o_menu_brand {{
                    &:hover, &:focus, &:active, &:focus:active {{
                        filter: $glowing-filter;
                    }}
                }}
                .o_grid_apps_menu__button {{
                    &:hover, &:focus, &:active, &:focus:active {{
                        i {{
                            filter: $glowing-filter;
                        }}
                    }}
                """)

            color_scheme.append(f"""
                }}
            }}
            """)

        if link_scheme:
            color_scheme.append(f"""
            a,
            .btn-link {{
            """)
            if color_link_text:
                color_scheme.append(f"""
                color: var(--app-link-text-color);
                """)
            if color_link_text_hover:
                color_scheme.append(f"""
                &:hover {{
                    color: var(--app-link-text-color-hover);
                }}
                """)

            color_scheme.append(f"""
            }}

            .o_form_view {{
                .o_horizontal_separator,
                .oe_stat_button .o_button_icon,
                .oe_stat_button .o_stat_value,
                .o_form_statusbar .o_statusbar_status .o_arrow_button.o_arrow_button_current {{
            """)
            if color_link_text:
                color_scheme.append(f"""
                    color: var(--app-link-text-color);
                """)

            color_scheme.append(f"""
                }}
            }}
            """)

        if button_scheme:
            color_scheme.append(f"""
            .btn-primary:not(.disabled),
            .o-autocomplete--dropdown-menu .ui-menu-item > a.ui-state-active {{
            """)
            if color_button_text:
                color_scheme.append(f"""
                color: var(--app-button-text-color);
                """)
            if color_button_bg:
                color_scheme.append(f"""
                background-color: var(--app-button-bg-color);
                border-color: var(--app-button-bg-color);
                """)
            if color_button_bg_hover:
                color_scheme.append(f"""
                &:hover {{
                    background-color: var(--app-button-bg-color-hover);
                    border-color: var(--app-button-bg-color-hover);
                }}
                """)

            color_scheme.append(f"""
            }}

            .o_searchview .o_searchview_facet .o_searchview_facet_label {{
            """)
            if color_button_text:
                color_scheme.append(f"""
                color: var(--app-button-text-color);
                """)
            if color_button_bg:
                color_scheme.append(f"""
                background-color: var(--app-button-bg-color);
             }}

            .o_required_modifier {{
                &:focus-within,
                input:hover, .o_field_many2one_selection:hover {{
                    --o-input-border-color: var(--app-button-bg-color);
                    --o-caret-color: var(--app-button-bg-color);
                }}
            }}
            """)

        if submenu_scheme:
            color_scheme.append(f"""
            .dropdown-item {{
            """)
            if color_submenu_text:
                color_scheme.append(f"""
                color: var(--app-submenu-text-color);
            }}
            """)
        return "\n".join(color_scheme) or "// No Web Company Color SCSS Content\n"

    def _scss_get_sanitized_values(self):
        self.ensure_one()
        values = dict(self.company_colors or {})
        values.update(
            {
                "color_navbar_bg": values.get("color_navbar_bg") or False,
                "color_navbar_bg_hover": values.get("color_navbar_bg_hover")
                or False,
                "color_navbar_border_bottom": values.get("color_navbar_border_bottom")
                or False,
                "color_navbar_text": values.get("color_navbar_text") or False,
                "color_button_bg": values.get("color_button_bg") or False,
                "color_button_bg_hover": values.get("color_button_bg_hover")
                or False,
                "color_button_text": values.get("color_button_text") or False,
                "color_link_text": values.get("color_link_text") or False,
                "color_link_text_hover": values.get("color_link_text_hover")
                or False,
                "color_submenu_text": values.get("color_submenu_text") or False,
            }
        )
        return values

    def _scss_generate_content(self):
        self.ensure_one()
        if not self.company_colors:
            return "// No Web Company Color SCSS Content\n"
        return self._get_scss_template(self._scss_get_sanitized_values())

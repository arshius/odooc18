{
    "name": "Web Responsive Dark Mode Fix",
    "summary": "Fix web_responsive app menu and systray styling in dark mode",
    "version": "18.0.1.0.0",
    "category": "Hidden",
    "author": "arshius",
    "license": "AGPL-3",
    "depends": [
        "web_responsive",
        "web_dark_mode",
    ],
    "assets": {
        "web.assets_variables_dark": [
            (
                "after",
                "web_dark_mode/static/src/scss/primary_variables.dark.scss",
                "web_responsive_dark_mode_fix/static/src/scss/app_menu_fix.dark.scss",
            ),
        ],
        "web.assets_web_dark": [
            "web_responsive_dark_mode_fix/static/src/scss/app_menu_item_fix.dark.scss",
            "web_responsive_dark_mode_fix/static/src/scss/menu_searchbar_fix.dark.scss",
            "web_responsive_dark_mode_fix/static/src/scss/mail_discuss_nav_fix.dark.scss",
        ],
    },
    "auto_install": True,
    "installable": True,
}


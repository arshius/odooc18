{
    "name": "Product Attribute Exclusion",
    "summary": "Auto-fill template on attribute exclusions and hide unavailable options in configurator",
    "version": "18.0.1.0.0",
    "category": "Product",
    "author": "arshius",
    "license": "AGPL-3",
    "depends": [
        "sale",
    ],
    "data": [
        "views/product_attribute_views.xml",
    ],
    "assets": {
        "web.assets_backend": [
            "product_attribute_exclusion/static/src/scss/product_configurator.scss",
        ],
    },
    "installable": True,
}


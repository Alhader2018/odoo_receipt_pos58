{
    "name": "POS 58mm Receipt Fix",
    "version": "18.0.1.0.0",
    "category": "Point of Sale",
    "summary": "Force ticket layout to 58mm so prices/totals stay visible",
    "depends": ["point_of_sale"],
    "assets": {
        # POS frontend bundle
        "point_of_sale._assets_pos": [
            "pos58_receipt/static/src/app/screens/receipt_screen/receipt_screen.scss",
        ],
    },
    "license": "LGPL-3",
    "application": False,
    "installable": True,
}

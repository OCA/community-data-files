# Copyright 2011 Numérigraphe SARL.
# Copyright 2015 Antonio Espinosa <antonio.espinosa@tecnativa.com>
# Copyright 2017 David Vidal <david.vidal@tecnativa.com>
# Copyright 2019 ACSONE SA/NV
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).

{
    "name": "European NACE partner categories",
    "version": "19.0.1.0.0",
    "author": "Numérigraphe SARL, Sistheo, Moduon, Odoo Community Association (OCA)",
    "website": "https://github.com/OCA/community-data-files",
    "category": "Localization",
    "data": [
        "security/ir.model.access.csv",
        "wizard/res_partner_industry_eu_nace_wizard_view.xml",
    ],
    "maintainers": ["rafaelbn", "yajo", "edlopen"],
    "depends": ["partner_industry_secondary"],
    "installable": True,
    "oca_data_manual": ["data/nace2.1.csv"],
    "post_init_hook": "post_init_hook",
    "license": "AGPL-3",
}

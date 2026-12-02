{
    "name": "France - FEC Import/Export (Community)",
    "version": "20.0.1.0.0",
    "category": "Accounting/Localizations",
    "summary": "French FEC accounting file import, export and validation (DGFiP)",
    "license": "LGPL-3",
    "description": """
French FEC tools for Odoo 20 Community
======================================

Import, export and validation of French accounting entries
(Fichier des Ecritures Comptables - FEC).

Main features
-------------

Validation:
- Validation of the 18 official FEC columns.
- UTF-8 and ISO-8859-15 encoding support.
- Accounting entry balance checks.
- Date and amount format validation.
- Rejection of invalid and non-finite amounts.

Import:
- Multi-company support.
- Dry-run simulation enabled by default.
- Detailed pre-import validation report.
- Optional creation of missing journals, accounts and partners.
- Preservation of original FEC entry identifiers.
- SHA-256 fingerprint-based duplicate detection.
- Database-level uniqueness protection.
- Import blocked when conflicting entries are detected.
- Optional automatic posting of accounting entries.
- Historical reconciliation using Odoo's native mechanism.

Export:
- Company and date range selection.
- Posted entries or all accounting entries.
- UTF-8 encoding by default.
- Optional ISO-8859-15 encoding.
- Strict encoding without silent character loss.
- Native Odoo FEC generation, including opening balances.
- Explicit confirmation before accounting lock.
- Separate FEC validation assistant.

Localization:
- English source messages.
- French translation through Odoo's standard i18n mechanism.
- Structured import and validation reports.
""",
    "author": "Joachim Buron Pilatre - Buron Pilatre Evasion",
    "company": "Buron Pilatre Evasion",
    "maintainer": "Buron Pilatre Evasion",
    "support": "jbpilatre@gmail.com",
    "depends": ["account", "l10n_fr", "l10n_fr_account"],
    "data": [
        "security/ir.access.csv",
        "views/fec_import_views.xml",
        "views/fec_validator_views.xml",
        "views/account_fr_fec_menu.xml",
    ],
    "installable": True,
    "application": False,
}

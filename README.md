# l10n_fr_fec_community — Odoo 20 Community

**Version:** 20.0.1.0.0  
**License:** LGPL-3  
**Author:** Joachim Buron Pilatre — Buron Pilatre Evasion  
**Maintainer:** Buron Pilatre Evasion, France  
**Support:** jbpilatre@gmail.com

## 1. Overview

A community module for importing, validating and exporting French accounting entries files (*Fichier des Écritures Comptables*, or FEC) in Odoo 20 Community.

The module provides accounting migration tools, structural validation, duplicate protection, multi-company management and historical reconciliation using Odoo's native accounting mechanisms.

It is designed for accountants, companies, Odoo integrators and developers working with French accounting data.

> This module performs structural and accounting consistency checks. It does not constitute official tax certification and does not replace validation using the applicable French tax authority (DGFiP) tools.

## 2. Main features

### FEC validation

- Validation of the 18 official FEC columns.
- UTF-8 and ISO-8859-15 encoding support.
- Header, column order and column count verification.
- Required field validation.
- Date and amount format verification.
- Rejection of invalid and non-finite numerical values.
- Debit and credit consistency checks.
- Accounting entry balance verification.
- Detailed validation reports.

### FEC import

- Multi-company support.
- Dry-run simulation enabled by default.
- Detailed pre-import reports.
- Optional creation of missing journals, accounts and partners.
- Preservation of original FEC identifiers and source information.
- SHA-256 fingerprint-based duplicate detection.
- Database-level uniqueness protection.
- Blocking of imports containing conflicting entries.
- Optional automatic posting of accounting entries.
- Historical reconciliation using Odoo's native mechanism.
- Foreign currency information support.

### FEC export

- Company and date range selection.
- Export of posted entries or all accounting entries.
- UTF-8 encoding by default.
- Optional ISO-8859-15 encoding.
- Strict encoding without silent character loss.
- Text field normalization.
- Separate FEC validation assistant.
- Automatic FEC filename generation.

### Localization

- English source messages.
- French translations using Odoo's standard i18n mechanism.
- Structured import and validation reports.
- Localized monetary amounts.

## 3. Requirements and installation

### Requirements

- Odoo 20 Community.
- PostgreSQL, as required by Odoo.
- Odoo Accounting module (`account`).
- French accounting localization (`l10n_fr`).
- Native French FEC export (`l10n_fr_account`).
- No direct dependency on Odoo Mates.

### Installation

1. Copy the `l10n_fr_fec_community` directory into an Odoo addons directory.
2. Restart the Odoo service.
3. Update the applications list.
4. Install **France - FEC Import/Export (Community)**.
5. Open the Accounting application.

The French localization provides the company SIREN information used to generate FEC filenames.

Always test the module on a copy of the target database before using it in production.

## 4. Access and navigation

The three FEC wizards are available from:

**Accounting > Reporting > FEC France (DGFiP)**

- Import FEC
- Export FEC
- Validate FEC

Access to the wizards is provided to the accounting group `account.group_account_user`.

The module relies on Odoo's native access rights and company restrictions. Operations remain subject to the permissions of the current user.

## 5. FEC validation

The validator checks the following elements:

- File encoding.
- Presence and exact order of the 18 FEC columns, including the supported Montant/Sens alternative.
- Pipe or tab separators; UTF-8 (including BOM) or ISO-8859-15.
- Number of columns in each row.
- Required fields.
- Dates using the `YYYYMMDD` format.
- Amounts using a decimal comma.
- Invalid numerical values, including `NaN`, `Infinity` and `-Infinity`.
- Debit and credit values that are simultaneously non-zero on the same line.
- Debit and credit balance for each accounting entry.

### Official FEC columns

| No. | Field |
|---:|---|
| 1 | JournalCode |
| 2 | JournalLib |
| 3 | EcritureNum |
| 4 | EcritureDate |
| 5 | CompteNum |
| 6 | CompteLib |
| 7 | CompAuxNum |
| 8 | CompAuxLib |
| 9 | PieceRef |
| 10 | PieceDate |
| 11 | EcritureLib |
| 12 | Debit |
| 13 | Credit |
| 14 | EcritureLet |
| 15 | DateLet |
| 16 | ValidDate |
| 17 | Montantdevise |
| 18 | Idevise |

Inconsistent completion of `Montantdevise` and `Idevise` is reported as a warning by the validator.

A successful validation means that the checks implemented by the module have passed. It does not guarantee full legal, accounting or tax compliance.

## 6. FEC import

### 6.1 Import options

The import wizard provides the following options:

- Target company.
- FEC source file.
- Dry-run simulation.
- Automatic creation of missing journals.
- Automatic creation of missing accounts.
- Automatic creation of missing partners.
- Automatic posting of imported accounting entries.

Dry-run simulation is enabled by default. Automatic creation and posting options should only be enabled when appropriate.

### 6.2 Dry-run simulation

The simulation analyzes the source file without creating accounting entries, journals, accounts or partners.

The report includes:

- Selected company and detected encoding.
- Number of entries and accounting lines to import.
- Number of identical entries already imported.
- Total debit and credit amounts.
- Existing and missing journals.
- Existing and missing accounts.
- Existing and missing partners.
- Blocking errors.

Review the simulation report before disabling simulation mode and performing an actual import.

### 6.3 Accounting entry creation

FEC lines are grouped into accounting entries and imported into the native Odoo models:

- `account.move`
- `account.move.line`

The module checks the balance of each accounting entry before creation. Creation is batched (up to 100 entries or 1,000 lines; an oversized entry is processed alone), without intermediate commits.

Original accounting dates and FEC source identifiers are retained.

Source information includes the original journal code, entry number, document reference, document date, source filename and SHA-256 fingerprint.

### 6.4 Duplicate detection and SHA-256 protection

Imported entries are identified using the combination of:

- Company.
- Original FEC journal code.
- Original FEC entry number.

The module compares the SHA-256 fingerprint of incoming entries with previously imported entries.

| Situation | Behaviour |
|---|---|
| Entry does not exist | Eligible for import |
| Existing entry with identical fingerprint | Skipped |
| Existing entry with a different fingerprint | Blocking error |
| Existing entry without a fingerprint | Blocking error |
| Multiple matching existing entries | Blocking error |

If a blocking conflict is detected, the actual import is refused. Existing entries are not overwritten, and new entries from the same conflicting import are not partially imported.

A PostgreSQL uniqueness constraint provides additional protection against duplicate source identifiers within the same company.

### 6.5 Multi-company management

The import wizard allows the user to select an authorized company.

Journal and account searches are performed in the context of the selected company.

Company-specific partners and shared partners are handled according to Odoo's company restrictions. Newly created partners are associated with the selected company.

Duplicate detection is company-specific, allowing identical FEC source identifiers to exist in different companies.

### 6.6 Missing journals, accounts and partners

The module can optionally create missing accounting master data.

Account types are assigned according to the implemented account classification rules.

Auxiliary partners require an unambiguous reference match and a consistent name when supplied. Duplicate references, inconsistent names, archived matches and name-only matches are blocking conflicts. Automatic creation requires a reference. Existing partners are not renamed or merged.

If automatic partner creation is disabled, a missing partner is not created. Missing partner information should therefore be reviewed before importing.

When creating journals, FEC journal codes are shortened to a maximum of five characters. Conflicting shortened codes are rejected.

Automatically created master data should always be reviewed by an accountant.

### 6.7 Automatic posting

Imported accounting entries can remain in draft or be posted automatically.

Automatic posting uses Odoo's native accounting mechanism and remains subject to the applicable accounting configuration and user permissions.

Draft imports are recommended when the accounting data requires additional review.

### 6.8 Historical reconciliation

The module uses the original `EcritureLet` references to reconstruct historical reconciliations through Odoo's native reconciliation mechanism.

When automatic posting is enabled, eligible imported accounting lines can be reconciled.

When entries remain in draft, the wizard displays a warning because reconciliation cannot be completed.

The module has been successfully tested with fully reconciled customer and supplier entries, resulting in zero residual balances.

Historical reconciliation references do not guarantee that all complex reconciliation scenarios or original reconciliation dates can be reproduced exactly.

### 6.9 Foreign currencies

When both `Montantdevise` and `Idevise` are provided, the module attempts to identify the currency in Odoo and preserve the foreign currency information.

An unknown currency results in an error.

When `Idevise` is provided without `Montantdevise`, the import is not blocked solely for this reason, but no corresponding foreign currency amount is reapplied to the accounting line.

Foreign currency results should be reviewed after import.

## 7. FEC export

### 7.1 Export options

The export wizard provides:

- Company selection.
- Start date.
- End date.
- Posted entries only or all entries.
- UTF-8 or ISO-8859-15 encoding.

The date range is based on the accounting date (`account.move.date`).

The module checks that the end date is not earlier than the start date and that the company SIREN contains nine digits.

The native Odoo FEC engine generates the export, including opening balances. Test mode is enabled by default and does not advance the accounting lock. Outside test mode, only posted entries without excluded journals are permitted, and explicit lock confirmation is required. File generation and encoding must succeed before the native accounting lock is advanced.

### 7.2 File format

The generated file uses:

| Property | Format |
|---|---|
| Default encoding | UTF-8 |
| Alternative encoding | ISO-8859-15 |
| Column separator | Pipe character |
| Line endings | CRLF |
| Number of columns | 18 |
| Decimal separator | Comma |
| Date format | YYYYMMDD |
| File extension | `.txt` |

The filename follows this convention:

`SIRENFECAAAAMMJJ.txt`

The filename is generated using the company SIREN and the selected end date.

### 7.3 Encoding protection

UTF-8 is the default export encoding.

ISO-8859-15 is available for compatibility with accounting systems requiring this encoding.

Encoding is performed strictly. Unsupported characters are not silently removed or replaced. If the selected encoding cannot represent the exported data, the user is informed.

### 7.4 Text normalization

To preserve the structure of the exported file, text fields are normalized as follows:

| Character | Export replacement |
|---|---|
| Pipe separator | Hyphen |
| Tabulation | Space |
| CRLF | Space |
| CR | Space |
| LF | Space |

Accented characters and supported currency symbols are preserved.

Normalization only affects the exported file. Original accounting data stored in Odoo remains unchanged.

### 7.5 Accounting consistency

Export line selection follows the native Odoo FEC engine.

The standalone validator checks entry balance; the export uses the native Odoo engine.

The exported reconciliation date (`DateLet`) is derived from the available Odoo reconciliation records. It may therefore differ from the original historical FEC reconciliation date.

## 8. Security and data integrity

The module includes the following safeguards:

- Dry-run simulation enabled by default.
- Company-specific accounting data selection.
- SHA-256 fingerprint comparison.
- Database-level duplicate protection.
- Blocking of conflicting imports.
- Accounting entry balance checks.
- Strict numerical validation.
- Strict export encoding.
- Non-destructive export text normalization.

The module uses native Odoo accounting models and reconciliation mechanisms.

Import and export require an authorized, active company. Existing assistants are restricted to their creator and, for import/export, to companies still authorized for that user. An authorized but inactive company permits reading existing assistants, not executing import/export. Revocation removes access. A new assistant is required to change company when a file is present. The validator is creator-only.

A narrowly scoped `sudo()` inspection checks excluded journals before company rules can hide them; it does not grant export access. Export generation and locking are protected by a savepoint. Import batches do not commit independently.

Test the intended permissions and company configuration before production deployment.

## 9. Sample files and testing

The distribution is intended to include synthetic FEC sample files under:

`tests/samples/`

These files contain fictional accounting entries and partners only.

The sample scenarios cover:

- Valid UTF-8 FEC.
- Valid ISO-8859-15 FEC.
- Missing FEC column.
- Unbalanced accounting entry.
- Invalid numerical amount.
- Positive and negative infinity.
- SHA-256 conflict involving an existing entry and a new entry.

No real customer, supplier or production accounting data is intended to be included in the public distribution.

The sample files support manual functional testing. A separate automated suite in `tests/` covers export, formats, security and transactional behavior.

## 10. Functional validation

Version 20.0.1.0.0 has undergone functional testing on an Odoo 20 Community installation running on Windows Server 2022.

| Test scenario | Result |
|---|---|
| UTF-8 validation | Passed |
| ISO-8859-15 validation | Passed |
| Invalid column detection | Passed |
| Unbalanced entry detection | Passed |
| Invalid and non-finite amount detection | Passed |
| Dry-run simulation | Passed |
| Import of accounting entries | Passed |
| Identical entry detection | Passed |
| SHA-256 conflict detection | Passed |
| Prevention of partial conflicting imports | Passed |
| Multi-company import | Passed |
| Automatic account creation | Passed for tested account types |
| Automatic journal creation | Passed |
| Automatic partner creation | Passed |
| PostgreSQL uniqueness constraint | Verified |
| Automatic posting | Passed |
| Customer reconciliation | Passed |
| Supplier reconciliation | Passed |
| UTF-8 export | Passed |
| ISO-8859-15 export | Passed |
| Export text normalization | Passed |
| Preservation of original accounting data | Passed |
| French translations | Passed for tested scenarios |

### Automated validation (2026-12-01)

A fresh Odoo 20 Community database with French localization and Odoo Mates accounting modules passed 23 tests (21 module tests and two native web tests), with zero failures and zero errors. The module was installed before Odoo Mates. This validates the tested configuration, not every deployment.

### Accounting import test results

A synthetic FEC containing four accounting entries and ten accounting lines was imported with automatic posting enabled.

| Control | Result |
|---|---:|
| Imported entries | 4 |
| Posted entries | 4 |
| Accounting lines | 10 |
| Total debit | EUR 3,600.00 |
| Total credit | EUR 3,600.00 |
| Reconciled accounting lines | 4 |
| Complete reconciliations | 2 |
| Remaining residual amounts | EUR 0.00 |

The same source identifiers were also successfully imported into two separate companies, with company-specific journals, accounts and partners.

These results apply to the tested configuration and scenarios. They do not represent exhaustive compatibility testing or official certification.

## 11. Limitations and recommendations

- FEC import reconstructs accounting entries, not the complete commercial history of the source accounting system.
- Original invoices, payments, tax configurations and other business objects are not automatically recreated.
- Native Odoo accounting sequences may differ from original FEC entry numbers.
- Original FEC identifiers are retained as source information.
- Automatically created journals, accounts and partners require accounting review.
- Complex partial reconciliations and foreign currency scenarios require additional testing.
- Missing SHA-256 fingerprints and multiple matching entries are handled by blocking rules but have not been independently exercised in the functional test campaign.
- Non-administrator access, company scope and revocation are covered by targeted tests; other permission combinations require review.
- The validator does not replace official DGFiP validation tools.
- Always back up the target database before performing a production import.

## 12. License

This module is released under the GNU Lesser General Public License, version 3 (LGPL-3), as declared in the module manifest.

## 13. Author and support

**Joachim Buron Pilatre**  
Buron Pilatre Evasion  
France

Email: jbpilatre@gmail.com

Feedback, bug reports, technical contributions and collaboration with the Odoo Community are welcome.

---

*Developed for Odoo 20 Community and French accounting requirements.*

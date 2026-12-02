# Changelog

## [20.0.1.0.0] — 2026-12-01 (distribution candidate)

### Added and changed
- Native Odoo FEC export with opening balances, strict encoding and explicit accounting-lock confirmation.
- Pipe/tab input, UTF-8 BOM and Montant/Sens support.
- Strict partner identification and blocking of ambiguous matches.
- Batched accounting entry creation and optimized pre-import searches.
- Creator-only assistant access, authorized-company restrictions and revocation checks.
- Server-side company-change protection and excluded-journal checks.
- Automated format, export, security and HTTP transaction tests.
- Updated French translation and documentation.

### Verification and limitations
- Fresh database installation and compatibility campaign: 23 tests, zero failures or errors (21 module tests, two native web tests).
- The final distribution package itself has not yet been installed and tested.
- Structural FEC checks do not constitute official certification. Complex reconciliation, currency and permission combinations remain outside exhaustive coverage.

## Initial internal release candidate — 2026-11-29

Initial release candidate prepared for Odoo 20 Community, following the initial internal version 1.0.

### Added

- Dry-run import simulation enabled by default, with detailed pre-import reports.
- Target company selection and company-scoped accounting master data searches.
- SHA-256 fingerprint comparison to distinguish identical entries from conflicting entries.
- Database-level uniqueness constraint for company, source journal code and source entry number.
- Export encoding selection: UTF-8 (default) or ISO-8859-15.
- Accounting entry balance checks in the standalone FEC validator.
- Structured, localized import reports and more specific conflict messages.

### Changed

- Conflicting entries block the entire import; existing entries are not overwritten.
- Existing entries without a fingerprint or with multiple matches are treated as blocking errors.
- Newly created partners are assigned to the selected company; eligible shared partners can be reused.
- Export text fields are normalized to prevent embedded separators, tabs and line breaks from disrupting the file structure, without changing stored accounting data.
- Export encoding is strict, preventing silent character loss.
- Improved import wizard layout and French translations, including Python translation markers required by Odoo 20.
- Updated manifest and English documentation.

### Fixed

- Unbalanced entries previously accepted by the standalone validator are now rejected.
- Non-finite numerical values (NaN and positive or negative infinity) are rejected.
- Source-entry uniqueness protection uses the Odoo 20 constraint declaration mechanism.
- French Python translations are recognized by Odoo's native translation reader.

### Functional verification

Manual tests on Odoo 20 Community, Windows Server 2022, confirmed:

- Validation and export in both supported encodings.
- Detection of malformed columns, invalid amounts and unbalanced entries.
- Simulation without creation of accounting entries or master data in the tested scenarios.
- Identical-entry skipping and rejection of a conflicting import containing a new entry.
- Import into two companies using company-specific journals and accounts, and shared or company-specific partners.
- Automatic account creation for the tested expense and bank account types.
- Presence of the PostgreSQL uniqueness constraint.
- Automatic posting of four synthetic entries (ten lines), with total debit and credit of EUR 3,600.00 each.
- Two complete native reconciliations (customer and supplier), with four reconciled lines and zero residual balances.
- Export text normalization without modification of stored source text.
- French translations for the tested simulation, conflict, validation and import reports.

### Known limitations and pending verification

- Effective permissions for non-administrator accounting users require further testing.
- Complex partial reconciliations, foreign currency scenarios and additional account classifications require further coverage.
- Missing-fingerprint and multiple-match blocking cases have not been independently exercised.
- Manual functional tests are not an automated test suite or official DGFiP certification.
- Clean installation of the final distribution archive remains to be verified before publication.


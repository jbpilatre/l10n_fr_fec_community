# FEC sample files — Odoo 20 Community

Module: `l10n_fr_fec_community` — version `20.0.1.0.0`

These synthetic fixtures are intended for manual functional testing. Use a disposable test database or a dedicated test company, never production accounting. They are not an automated test suite or evidence of official tax certification.

## Sample files

| File | Expected result |
|---|---|
| `fec_test_utf8.txt` | Valid UTF-8 file: 4 entries, 10 lines |
| `fec_test_iso8859_15.txt` | Valid ISO-8859-15 file: 4 entries, 10 lines |
| `fec_test_colonne_absente.txt` | Invalid header / missing column |
| `fec_test_desequilibre.txt` | Unbalanced VT0001 entry: debit 1,250.00, credit 1,200.00 |
| `fec_test_montant_invalide.txt` | Invalid amount: NaN |
| `fec_test_infinity.txt` | Invalid amount: Infinity |
| `fec_test_infinity_negatif.txt` | Invalid amount: -Infinity |
| `fec_test_conflit_sha256.txt` | SHA-256 conflict after importing the original UTF-8 fixture |

## 1. Validation

Open Accounting > Reporting > FEC France (DGFiP) > Validate FEC. Validate both valid encoding fixtures and the five malformed fixtures. Both valid files should pass; each malformed file should report the corresponding error. The conflict fixture is intended for import testing, not duplicate detection by the standalone validator.

## 2. Simulation and import

Select a test company with French accounting localization and EUR currency. Use `fec_test_utf8.txt` in the Import FEC wizard. Keep simulation enabled. Review missing journals, accounts and partners; enable their automatic creation only in the test company if necessary. Repeat the simulation and verify that no accounting entries or master data were created.

Expected totals: 4 entries, 10 lines, EUR 3,600.00 debit and EUR 3,600.00 credit. The fixtures use journal codes VT, AC and BQ, and fictional auxiliary references CLI001 and FOU001. Existing master data may change the simulation report.

Disable simulation only after reviewing the report. Import with automatic posting disabled for the draft test. Verify the four entries and ten lines. Re-run the same file: all four entries should be skipped as identical, with no new entries created.

## 3. SHA-256 conflict

In the same company, after importing the original UTF-8 file, simulate `fec_test_conflit_sha256.txt`. Expected: one new candidate entry (VT9999), three candidate lines, three identical entries skipped and one blocking conflict (VT0001). Candidate debit and credit totals are EUR 1,200.00 each.

Attempt the actual import in the test company. It must be refused in full. Verify that VT9999 was not created and the original entries were not overwritten. Repeat the simulation to confirm the same result.

## 4. Multi-company and posting

Use a second authorized test company with its own accounting configuration. Simulate the original UTF-8 fixture: the four source identifiers should be eligible for import if not previously imported into that company. Check company-specific journals, accounts and partners; shared partners may be reused.

After reviewing the simulation, import into this second company with automatic posting enabled. Expected results for a compatible configuration:

| Control | Expected |
|---|---:|
| Posted entries | 4 |
| Accounting lines | 10 |
| Debit / credit | EUR 3,600.00 each |
| Reconciled receivable/payable lines | 4 |
| Full reconciliations | 2 |
| Residual amounts on reconciled lines | EUR 0.00 |

The customer reconciliation is EUR 1,200.00 and the supplier reconciliation EUR 600.00. Posting and reconciliation depend on native Odoo permissions and accounting configuration.

## 5. Export

Export the test company for January 2024 in both encodings, using posted entries only. A valid nine-digit company SIREN is required by the export wizard. Validate both exports and compare their decoded contents. If the company contains only these four posted entries, expect 10 accounting lines and balanced totals of EUR 3,600.00. Native Odoo sequences and reconciliation dates may differ from the source fixture.

## Scope

The sample campaign covers the scenarios above, not every account type, currency, reconciliation pattern or user permission profile. The ISO fixture is a separate encoding validation example; use the original UTF-8 fixture for repeat-import and conflict tests. Do not include production exports or personal data in this directory.

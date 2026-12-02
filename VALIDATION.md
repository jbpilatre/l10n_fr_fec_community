# Validation report — 1 December 2026

Module: l10n_fr_fec_community 20.0.1.0.0 (LGPL-3). Target: Odoo 20 Community.

## Executed tests
Server logs dated 1 December 2026 show 21/21 successful post-tests at 11:02 and 12:24 on the development database, and 23/23 at 13:45 on the fresh-installation test database (21 module tests and two native web tests). No failures or errors in those campaigns. The final environment included Odoo Mates accounting modules. The earlier 10:53 campaign had one failure, subsequently corrected. The final campaign took 117.04 seconds including asset preparation. Coverage includes export, formats, access restrictions, company isolation and transaction rollback. These tests are not exhaustive.

## Historical export comparison
Direct comparison of the two supplied UTF-8 exports: 10,008 and 10,024 accounting lines, respectively; all 10,008 original lines retained byte-for-byte as decoded lines, including multiplicity; 16 additional lines. Both exports contain 18 fields on every accounting line. Real accounting files are not distributed.

## DGFiP structural checks
The operator reported successful Test Compta Demat checks during development. The original official tool report was not available for independent reinspection when preparing this release. Structural checks are not certification of the software, accounting accuracy or evidential value.

## Release checks and limitations
Python syntax and XML parsing checked statically; French PO and POT catalogs parsed and message identifiers compared (135 entries each). The final archive uses the tested installed sources, updated documentation and translations, including the operator's latest POT. No Python, XML or access-control source changes were introduced during packaging. The final packaged archive and updated translations have not been reinstalled or executed under Odoo. Twelve synthetic text fixtures/samples retained; legacy data directory and compiled caches excluded. No production database modification. Server logs showed filestore warnings and a shutdown hang after successful tests; the operator restored the service and resolved the browser display issue by clearing its cache. Root cause of shutdown hang not established. No claim of compatibility with other Odoo versions or official fiscal certification.

from datetime import date
from unittest.mock import patch

from odoo.exceptions import UserError
from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestFecExport(TransactionCase):
    def wizard(self, **extra):
        company = self.env.company
        vals = dict(company_id=company.id, date_from=date(2024, 1, 1),
                    date_to=date(2024, 12, 31), test_file=True,
                    export_type="official", fec_encoding="utf-8")
        vals.update(extra)
        return self.env["l10n_fr.fec.export.wizard"].with_context(
            allowed_company_ids=[company.id]).create(vals)

    def test_encoding(self):
        data = "Café €".encode()
        self.assertEqual(self.wizard()._fec_encode(data), data)
        w = self.wizard(fec_encoding="iso-8859-15")
        self.assertEqual(w._fec_encode(data), data.decode().encode("iso-8859-15"))
        with self.assertRaises(UserError):
            w._fec_encode("JournalCode|EcritureLib\nOD|—".encode())

    def test_inactive_company(self):
        other = self.env["res.company"].create({"name": "FEC inactive test"})
        w = self.wizard(company_id=other.id)
        with self.assertRaises(UserError):
            w.create_fec_report_action()
        self.assertFalse(w.fec_file)

    def test_confirmation_and_scope(self):
        for extra in ({}, {"export_type": "nonofficial", "fec_confirm_lock": True}):
            w = self.wizard(test_file=False, **extra)
            with self.assertRaises(UserError):
                w.create_fec_report_action()
            self.assertFalse(w.fec_file)

    def test_encoding_failure_before_lock(self):
        w = self.wizard(test_file=False, fec_confirm_lock=True,
                        fec_encoding="iso-8859-15")
        company = w.company_id
        initial = company.fiscalyear_lock_date
        def stream(record):
            yield "JournalCode|EcritureLib\nOD|—".encode()
        with patch.object(type(w), "_get_fec_stream", stream), \
             patch.object(type(company), "write", side_effect=AssertionError("Unexpected company write")):
            with self.assertRaises(UserError):
                w.create_fec_report_action()
        self.assertFalse(w.fec_file)
        self.assertFalse(w.test_file)
        self.assertTrue(w.fec_confirm_lock)
        self.assertEqual(company.fiscalyear_lock_date, initial)

    def test_direct_confirmation(self):
        w = self.wizard(test_file=False)
        with patch.object(type(w.company_id), "write", side_effect=AssertionError("Unexpected company write")):
            with self.assertRaises(UserError):
                w.with_context(fec_test_mode=True).generate_fec()
        self.assertFalse(w.fec_file)

    def test_direct_inactive_company(self):
        other = self.env["res.company"].create({"name": "FEC direct inactive"})
        w = self.wizard(company_id=other.id)
        with self.assertRaises(UserError):
            w.generate_fec()
        self.assertFalse(w.fec_file)

    def test_direct_encodings(self):
        data = "JournalCode|EcritureLib\nOD|Café €\n".encode()
        def stream(record):
            yield data
        for encoding in ("utf-8", "iso-8859-15"):
            w = self.wizard(fec_encoding=encoding)
            with patch.object(type(w), "_get_fec_stream", stream), \
                 patch.object(type(w.company_id), "write", side_effect=AssertionError("Unexpected company write")):
                result = w.generate_fec()
            self.assertEqual(b"".join(result["file_content"]), data.decode().encode(encoding))
            self.assertTrue(w.fec_file)
            self.assertEqual(w.filename, result["file_name"])
            self.assertTrue(w.test_file)

    def test_direct_lock_order(self):
        w = self.wizard(test_file=False, fec_confirm_lock=True,
                        fec_encoding="iso-8859-15")
        events = []
        def stream(record):
            self.assertTrue(record.test_file)
            events.append("stream")
            yield "JournalCode|EcritureLib\nOD|Café €\n".encode()
        def lock(record, vals):
            self.assertEqual(record, w.company_id)
            self.assertTrue(w.fec_file)
            self.assertEqual(vals, {"fiscalyear_lock_date": w.date_to})
            events.append("lock")
            return True
        # A future end date ensures the native lock condition is exercised.
        w.date_to = max(w.date_to, date(2099, 12, 31))
        with patch.object(type(w), "_get_fec_stream", stream), \
             patch.object(type(w.company_id), "write", lock):
            w.generate_fec()
        self.assertEqual(events, ["stream", "lock"])
        self.assertFalse(w.test_file)
        self.assertFalse(w.fec_confirm_lock)

    def test_direct_encoding_failure(self):
        w = self.wizard(test_file=False, fec_confirm_lock=True,
                        fec_encoding="iso-8859-15")
        def stream(record):
            yield ("JournalCode|EcritureLib\nOD|" + chr(0x2014)).encode()
        with patch.object(type(w), "_get_fec_stream", stream), \
             patch.object(type(w.company_id), "write", side_effect=AssertionError("Unexpected company write")):
            with self.assertRaises(UserError):
                w.generate_fec()
        self.assertFalse(w.fec_file)
        self.assertFalse(w.test_file)
        self.assertTrue(w.fec_confirm_lock)

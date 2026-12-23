import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent
PROFILE_TYPES = {"school", "clinic_hospital", "police_station"}


class PublicSectorAssetsTests(unittest.TestCase):
    def load_json(self, path):
        with path.open(encoding="utf-8-sig") as source:
            return json.load(source)

    def test_all_public_assets_parse(self):
        paths = [
            ROOT / "air-config-public.json",
            ROOT / "open-air-schema-v0.1.json",
            ROOT / "air-trace-public.jsonld",
            *(ROOT / "profiles").glob("*.json"),
        ]
        for path in paths:
            with self.subTest(path=path.name):
                self.load_json(path)

    def test_profiles_are_complete_and_have_conservative_defaults(self):
        profiles = {
            self.load_json(path)["sector_type"]: self.load_json(path)
            for path in (ROOT / "profiles").glob("*.json")
        }
        self.assertEqual(set(profiles), PROFILE_TYPES)
        for sector, profile in profiles.items():
            with self.subTest(sector=sector):
                self.assertTrue(profile["terminology"]["beneficiary_label"])
                self.assertTrue(profile["terminology"]["frontline_operator_role"])
                self.assertTrue(profile["terminology"]["approving_authority_role"])
                self.assertTrue(profile["approval_boundaries"]["mandatory_human_approval_actions"])
                self.assertNotEqual(
                    profile["approval_boundaries"]["default_autonomy_mode"],
                    "autonomous_execute",
                )

        self.assertTrue(
            profiles["clinic_hospital"]["safeguarding_and_rights"][
                "autonomous_diagnosis_or_prescription_prohibited"
            ]
        )
        self.assertTrue(
            profiles["school"]["safeguarding_and_rights"][
                "automated_disciplinary_or_exclusion_prohibited"
            ]
        )
        self.assertTrue(
            profiles["police_station"]["safeguarding_and_rights"][
                "automated_suspect_bail_arrest_or_detention_profiling_prohibited"
            ]
        )

    def test_trace_contains_each_sector_and_non_certifying_status(self):
        traces = self.load_json(ROOT / "air-trace-public.jsonld")
        self.assertEqual({trace["sector_type"] for trace in traces}, PROFILE_TYPES)
        self.assertTrue(all(
            trace["public_value_ledger"]["assessment"]
            == "recorded_outcome_not_independently_verified"
            for trace in traces
        ))
        for trace in traces:
            with self.subTest(trace=trace["trace_id"]):
                self.assertIn(
                    trace["safeguarding_declarations"]["assessment_status"],
                    {"declared_unverified", "not_assessed"},
                )
                self.assertNotIn("compliant", trace["safeguarding_declarations"])
                self.assertNotIn("verified", trace["public_value_ledger"])

    def test_dashboard_contains_filter_and_safe_labels(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        for sector in PROFILE_TYPES:
            self.assertIn(f'value="{sector}"', html)
        self.assertIn("function esc(value)", html)
        self.assertIn("Load Embedded Sample", html)
        self.assertIn("not certify", html)
        self.assertIn("NO_AUTOMATED_SUSPECT_PROFILING", html)
        self.assertNotRegex(html, r'<script[^>]+src="https?://')
        self.assertNotIn("tbody.innerHTML +=", html)
        self.assertNotRegex(html, r'\$\{\s*r\.[A-Za-z_]')
        self.assertIn("Governance vortex", html)
        self.assertIn("MIT risk domains", html)
        self.assertIn("Stop compliance", html)
        self.assertIn("Evidence coverage", html)
        self.assertIn("Executive PDF Report", html)

    def test_public_v04_playbook_covers_shared_controls(self):
        playbook = (ROOT / "open-air-playbook.html").read_text(encoding="utf-8")
        for phrase in (
            "Governance vortex",
            "Evidence coverage",
            "MIT-D7",
            "Stop and escalation compliance",
            "Slattery et al., CC BY 4.0",
            "not certification",
        ):
            self.assertIn(phrase, playbook)


if __name__ == "__main__":
    unittest.main()


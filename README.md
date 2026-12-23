# Open A.I.R. Public Sector Protocol v0.1

The public-sector edition is a separate product surface for schools, clinics/hospitals, and police stations. It shares the Open A.I.R. governance model while replacing corporate revenue framing with public-service safeguarding, readiness, accessibility, service continuity and human-rights-oriented controls.

## Files

- `index.html` — offline-capable sector dashboard with an All/Schools/Clinics & Hospitals/Police Stations switcher.
- `air-config-public.json` — shared v0.1 baseline configuration.
- `open-air-schema-v0.1.json` — Draft 2020-12 policy schema.
- `air-trace-public.jsonld` — synthetic multi-sector sample traces.
- `profiles/school.json`, `profiles/clinic_hospital.json`, `profiles/police_station.json` — extensible terminology, safeguards, approval boundaries and KPI profiles.
- `test_public_sector.py` — focused checks for JSON consistency and unsafe autonomous boundaries.

## Sector model

Each institution selects a sector profile. The dashboard does not require separate codebases for each public-service domain. A profile defines the beneficiary label, frontline and approving roles, registry terminology, allowed assistance, actions requiring human approval, and public-value KPI names.

The current reference profiles prohibit:

- Autonomous diagnosis or prescription in health settings.
- Automated learner disciplinary decisions or exclusion.
- Automated suspect, arrest, bail or detention profiling.

These are design controls in this prototype, not a complete legal or operational enforcement layer.

## Readiness and safeguards

The dashboard records declarations for infrastructure, power resilience, connectivity, manual fallback, vulnerable-person protection and domain-specific data safeguards. The terms “verified”, “compliant” and “protected” are deliberately avoided unless an authorized external review process supplies evidence. A displayed hold or approval is a recorded outcome, not proof that a real-world system obeyed it.

Mappings to POPIA, the UN Children’s guidance, health, education, policing, retention and procurement requirements are informative only. They are not certification or legal advice.

## Local use

Open `index.html` directly and select **Load Embedded Sample**, or serve the folder over HTTP(S) to auto-load `air-trace-public.jsonld`. Uploads are parsed in the browser and are not sent to a server by the dashboard.

## Tests

```powershell
python -m unittest -v public-sector.test_public_sector
```

## License

Copyright © 2026 **Buhle Rachel Miya-Mabaso**. The public-sector reference
materials are licensed under **AGPL-3.0-or-later**. Modified network-deployed
versions must comply with the AGPL source-availability requirements.

Commercial vendors or closed-source integrators may request a separate Apache
2.0 or custom license through S.I.L.K Intelligence by writing to
**insights@silkintelligence.tech**. Downloading this public repository does not
grant commercial Apache rights.

Use synthetic data in demos and never publish patient, learner, victim, witness,
offender or employee records in a public trace.


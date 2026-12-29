# Open A.I.R. Public Sector Protocol v0.1

The public-sector edition is a separate product surface for schools, clinics/hospitals, and police stations. It shares the Open A.I.R. governance model while replacing corporate revenue framing with public-service safeguarding, readiness, accessibility, service continuity and human-rights-oriented controls.

## Public quickstart

Open A.I.R. is open access and requires no Cloudflare sign-in:

```powershell
git clone <repository-url>
python -m unittest -v
Start-Process .\public-sector\index.html
```

For a served demo, run `python -m http.server 8000` from the repository root
and open `http://localhost:8000/public-sector/`. The dashboard auto-loads its
adjacent synthetic trace over HTTP(S); the embedded sample and browser upload
remain available offline.

## Files

- `index.html` — offline-capable sector dashboard with an All/Schools/Clinics & Hospitals/Police Stations switcher.
- `air-config-public.json` — shared v0.1 baseline configuration.
- `open-air-schema-v0.1.json` — Draft 2020-12 policy schema.
- `air-trace-public.jsonld` — synthetic multi-sector sample traces.
- `profiles/school.json`, `profiles/clinic_hospital.json`, `profiles/police_station.json` — extensible terminology, safeguards, approval boundaries and KPI profiles.
- `test_public_sector.py` — focused checks for JSON consistency and unsafe autonomous boundaries.
- `open-air-playbook.html` — public-sector implementation and safeguards guide.

## Sector model

Each institution selects a sector profile. The dashboard does not require separate codebases for each public-service domain. A profile defines the beneficiary label, frontline and approving roles, registry terminology, allowed assistance, actions requiring human approval, and public-value KPI names.

The current reference profiles prohibit:

- Autonomous diagnosis or prescription in health settings.
- Automated learner disciplinary decisions or exclusion.
- Automated suspect, arrest, bail or detention profiling.

These are design controls in this prototype, not a complete legal or operational enforcement layer.

The sector dashboard and gateway also inherit the Open A.I.R. v0.1 fail-closed
runtime invariants:

- `ESCALATION_DOWNGRADE_BLOCKED` prevents suppression or downgrade of held
  One-Way Door escalation.
- `SUB_AGENT_SPAWN_DEPTH_EXCEEDED` keeps child-agent spawning denied by default.
- `PERMISSION_TOKEN_BINDING_MISMATCH` binds temporary permissions to one agent
  and task.
- `RAW_ALERT_SUMMARIZATION_COLLAPSE_BLOCKED` prevents raw risk flags from
  being filtered out of human review.
- `STATE_DIFF_APPROVAL_MISMATCH` detects an observed service-state mutation
  that differs from the approved EHR, EMIS, case-management or CRM state diff.
- `TELEPHONE_GAME_SCOPE_CREEP_DETECTED` prevents downstream agents from
  widening the original tool allowlist, changing the parent goal or exceeding
  the configured handoff depth.

Server operators control enforcement mode and security thresholds through
trusted configuration. Public callers cannot select Shadow Mode or weaken
grounding, supervisor-review or memory restrictions in `/evaluate`.

## Readiness and safeguards

The dashboard records declarations for infrastructure, power resilience, connectivity, manual fallback, vulnerable-person protection and domain-specific data safeguards. The terms “verified”, “compliant” and “protected” are deliberately avoided unless an authorized external review process supplies evidence. A displayed hold or approval is a recorded outcome, not proof that a real-world system obeyed it.

Mappings to POPIA, the UN Children’s guidance, health, education, policing, retention and procurement requirements are informative only. They are not certification or legal advice.

## Local use

Open `index.html` directly and select **Load Embedded Sample**, or serve the folder over HTTP(S) to auto-load `air-trace-public.jsonld`. Uploads are parsed in the browser and are not sent to a server by the dashboard.

## Tests

```powershell
python -m unittest -v
python verify_release.py
```

GitHub Actions runs the same release verifier on pushes and pull requests and
publishes the plain-English security assurance report as a build artifact.

## License

Copyright © 2026 **_S.I.L.K Intelligence**. Public-sector specification,
schema and JSON-LD artifacts are licensed under **Apache License 2.0**. The
reference dashboard/runtime is licensed under **AGPL-3.0**, and modified
network-deployed versions must comply with the AGPL source-availability
requirements.

Commercial vendors or closed-source integrators may request a separate Apache
2.0 or custom license for the AGPL-covered runtime through S.I.L.K Intelligence:
**insights@silkintelligence.tech**. Downloading the public repository does not
grant commercial runtime rights.

See `../LICENSING.md` for the complete v0.1 artifact map, MIT AI Risk
Repository attribution, standards disclaimer and trademark notice.

Use synthetic data in demos and never publish patient, learner, victim, witness,
offender or employee records in a public trace.


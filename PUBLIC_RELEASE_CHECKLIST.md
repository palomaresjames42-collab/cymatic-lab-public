# CymaticLab Public Release Checklist

**Purpose:** prevent accidental disclosure when moving educational material from the private CymaticLab workspace into this public repository.

## 1. Source and ownership review

- [ ] Contributor and source provenance is known.
- [ ] No third-party proprietary text, figures, datasets, or code is included without permission or a compatible license.
- [ ] No unpublished manuscript, private notebook, private research log, or private repository history is copied wholesale.
- [ ] Copyright and license statements are accurate for every included file.
- [ ] No patent-sensitive disclosure is made before an appropriate IP review.

## 2. Data privacy

- [ ] All example datasets are synthetic or explicitly approved for publication.
- [ ] No raw lab data, sample identifiers, personal information, customer information, or confidential metadata is included.
- [ ] No local paths, usernames, private URLs, device identifiers, or hidden metadata remain.
- [ ] No credentials, tokens, private keys, certificates, or secrets are present.
- [ ] Screenshots and figures have been inspected for embedded private information.

## 3. Scientific evidence and wording

- [ ] Hypotheses are labelled as hypotheses.
- [ ] Simulated outputs are labelled simulated.
- [ ] Synthetic test fixtures are labelled synthetic.
- [ ] Reported observations are not presented as independently verified measurements.
- [ ] No CNFT/CAG validation or allotrope conversion is claimed without appropriate evidence.
- [ ] Limitations, assumptions, and competing explanations are included.
- [ ] Every scientific claim has a source or is explicitly identified as a proposal.

## 4. Software and security

- [ ] No private API endpoints, deployment topology, internal credentials, or private configuration is exposed.
- [ ] Dependencies and licenses are reviewed.
- [ ] Tests run from a clean environment.
- [ ] Examples do not require privileged access or control laboratory equipment.
- [ ] Public issues and contributions do not invite confidential or controlled data.

## 5. Release record

| Field | Value |
|---|---|
| Source commit / PR | |
| Reviewer | |
| Date | |
| Data classification | |
| License review | |
| Scientific wording review | |
| Security review | |
| Decision | HOLD / APPROVED FOR PUBLIC RELEASE |

**Default decision is HOLD.** A file is not public-safe merely because it is already in a Git repository. Approval applies only to the exact reviewed commit and file set.

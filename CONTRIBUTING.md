# Contributing to the LYRA Open Engineering Directory

Corrections and proposals are welcome. This is a curated engineering directory, not a popularity ranking or an endorsement of particular vendors.

## Entry requirements

1. Prefer the original authors' official homepage and original upstream source repository. A project hosted on GitLab, SourceForge, a self-hosted Git server, or GitHub is welcome.
2. Include a specific license identifier where reliably documented, otherwise use `Check upstream LICENSE`. License names are **not** automatically legal clearance for third-party assets, pretrained model weights, datasets, plugins or commercial use.
3. If a model is only *source-available* and its weights have a custom restrictive license, place it in `Restricted AI 3D`, with a clearly disclosed note. Do not call restricted models OSI open-source.
4. Use the maturity labels `Established`, `Active`, `Emerging`, `Research`, `Experimental`, `Legacy`. They are editorial judgments, not a real-time measurement of repository health.
5. Describe *how* it runs on Ubuntu: native desktop, Python/Linux, browser, build from source, Docker, or NVIDIA CUDA. Avoid claiming Ubuntu 22.04 support without testing/documentation.
6. Be concise and neutral. No referral or monetized affiliate links.

## Edit and verify

`catalog/tools.tsv` is the only manually edited catalog source. It is UTF-8 tab-separated with the columns:

`category`, `name`, `official_url`, `source_url`, `license`, `license_scope`, `maturity`, `ubuntu_support`, `notes`.

Run:

```bash
python3 scripts/build.py
python3 scripts/validate.py
```

Commit your edit and all regenerated `README.md`, `index.html`, `catalog/tools.csv`, and `catalog/tools.json` files. The CI workflow checks that generated files have not drifted.

For license corrections, link to the current upstream LICENSE or official documentation in your PR description. For Ubuntu claims, include tested distro/release and hardware when possible. Upstream products can change after the catalog's snapshot date.

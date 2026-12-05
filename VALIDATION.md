# Validation evidence

Architecture edition · Windows · Python 3.10.11 · 2026-12-05

| Check | Result | Scope |
| --- | --- | --- |
| Local architecture validator | Passed, zero errors | Local links, JSON syntax, SVG XML and fourteen graph assets |
| Contract unit tests | 8 passed | Profile schema, mandatory security flags, development guard, bounds and event schema |
| Visual inspection | Passed for representative assets | Rendered banner and high-level diagram in Chromium |
| Deterministic archive | Passed | Two consecutive archive builds produced identical SHA-256 |
| Extracted manifest | Passed | All 73 listed source files matched their hashes |
| Clean extraction validator | Passed | All 74 archive files inspected with zero errors |
| Clean virtual environment | Passed | Public pinned test dependencies installed on Windows |
| Extracted contract tests | 8 passed | Tests executed from the extracted package using its fresh virtual environment |

Run `python scripts/validate.py` for architecture integrity. Install requirements-test.txt in a local virtual environment and run `python -m unittest discover -s tests -v` for contract tests. Run `python scripts/package.py` for deterministic packaging. The final archive digest is stored in dist/checksums.sha256.

These checks validate architecture artifacts and schemas. They do not exercise runtime tenant authorization. Terraform format/init/validate/mock tests, application tests, frontend build, security scanners, Linux-native installation and live AWS integration remain unexecuted. The complete commercial product is pending implementation.

Package reproducibility covers the source archive under equivalent inputs. Full application build reproducibility, dependency hash locking and service behavior remain separate acceptance work.

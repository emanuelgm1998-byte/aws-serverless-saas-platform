# Architecture quick start

Requires Python 3.10 or later. From the repository root run the local checks and create the source package.

```bash
python scripts/validate.py
python scripts/package.py
```

Open README.md and architecture/diagrams/README.md to inspect the design. SVG files render directly on GitHub. Mermaid files provide editable diagrams and source.json records the graph catalog. Read docs/STACK-CONTRACTS.md before implementing the five Terraform roots.

The archive created by package.py is the architecture source package. Complete product installation, local SaaS execution and cloud deployment remain pending engineering.

## Optional contract tests

Create a local virtual environment and install requirements-test.txt, then run the schema tests. These tests validate configuration and event contracts. Application tenant-isolation testing remains pending.

```bash
python -m pip install -r requirements-test.txt
python -m unittest discover -s tests -v
```

PYTHON ?= python
PROFILE := examples/brightpath-profile.toml
DATE := --effective-date 2026-12-01
OUT := examples/outputs

.PHONY: install test lint typecheck check examples examples-binary build clean

install:
	$(PYTHON) -m pip install -e ".[dev]"

test:
	pytest --cov

lint:
	ruff check .
	ruff format --check .

typecheck:
	mypy

check: lint typecheck test
	policyforge validate --strict

# Markdown examples are deterministic (fixed effective date); CI fails if they drift.
examples:
	policyforge pack -f ISO27001 --profile $(PROFILE) $(DATE) -o $(OUT)/iso27001 --formats md
	policyforge generate -f "SOC 2" -t "Access Control" --profile $(PROFILE) $(DATE) -o $(OUT)/cross-framework/soc2-access-control.md
	policyforge generate -f "NIST CSF" -t "Incident Response" --profile $(PROFILE) $(DATE) -o $(OUT)/cross-framework/nist-csf-incident-response.md
	policyforge generate -f GDPR -t "Vendor Management" --profile $(PROFILE) $(DATE) -o $(OUT)/cross-framework/gdpr-vendor-management.md
	policyforge generate -f CIS -t "Business Continuity" --profile $(PROFILE) $(DATE) -o $(OUT)/cross-framework/cis-business-continuity.md

# PDF and Word files embed creation timestamps, so they are refreshed on demand only.
examples-binary:
	policyforge generate -f ISO27001 -t "Access Control" --profile $(PROFILE) $(DATE) -o $(OUT)/iso27001/access-control.pdf
	policyforge generate -f ISO27001 -t "Access Control" --profile $(PROFILE) $(DATE) -o $(OUT)/iso27001/access-control.docx

build:
	$(PYTHON) -m build

clean:
	rm -rf build dist .pytest_cache .mypy_cache .ruff_cache .coverage htmlcov policies-out

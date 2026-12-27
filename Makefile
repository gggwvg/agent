TEST_FILES := $(filter-out tests/test_helpers.sh,$(wildcard tests/test_*.sh))
SMOKE_TESTS := $(patsubst tests/test_%.sh,smoke-%,$(TEST_FILES))

.PHONY: test verify-docs verify-generated verify-scripts verify-routing verify-unit package regenerate $(SMOKE_TESTS)

test: verify-docs verify-generated verify-routing verify-scripts verify-unit $(SMOKE_TESTS)

verify-docs:
	python3 scripts/verify_skills.py --root .
	python3 scripts/check_guidance_budget.py
	python3 scripts/check_guidance_budget.py --self-test
	python3 scripts/check_evals.py --root .

verify-unit:
	@if python3 -c "import pytest" 2>/dev/null; then \
	  python3 -m pytest tests/python/ -q; \
	else \
	  echo "verify-unit: skipped (pytest not installed; run: pip install --user pytest)"; \
	fi

regenerate:
	python3 scripts/build_metadata.py

verify-generated:
	python3 scripts/build_metadata.py --check

verify-routing:
	python3 scripts/check_routing_drift.py --root .

SHELL_SOURCES := $(wildcard scripts/*.sh skills/*/scripts/*.sh)
PY_SOURCES := $(wildcard scripts/*.py skills/*/scripts/*.py)

verify-scripts:
	git diff --check
	@for file in $(SHELL_SOURCES); do bash -n "$$file" || exit $$?; done
	@echo "bash -n: ok"
	@for file in $(TEST_FILES) tests/test_helpers.sh; do bash -n "$$file" || exit $$?; done
	@echo "bash -n tests/: ok"
	@if command -v shellcheck >/dev/null 2>&1; then \
	  shellcheck $(SHELL_SOURCES) && echo "shellcheck: ok"; \
	else \
	  echo "shellcheck: skipped (not installed)"; \
	fi
	python3 -m py_compile $(PY_SOURCES)
	@echo "py_compile: ok"

$(SMOKE_TESTS): smoke-%: tests/test_%.sh
	bash $<

package:
	./scripts/package-skill.sh

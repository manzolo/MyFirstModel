.PHONY: help test

help: ## Show this help
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | sed -E 's/:.*## /\t/'

test: ## Known results for every lesson, then prove the tests catch broken lessons
	python3 -m unittest -q tests.test_lessons
	python3 tests/mutants.py

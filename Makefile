.PHONY: help test serve check-page

help: ## Show this help
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | sed -E 's/:.*## /\t/'

test: ## Known results for every lesson and for the page renderer, then prove the tests catch broken lessons
	python3 -m unittest -q tests.test_lessons
	python3 tests/mutants.py
	node --test --test-reporter=dot tests/site.test.mjs

serve: ## Serve the page at http://localhost:8000 (the lessons, runnable in the browser)
	python3 -m http.server 8000 --bind 127.0.0.1

check-page: ## Open the page in headless Chrome, run every step, compare with the terminal (needs the network)
	node tools/check-page.mjs

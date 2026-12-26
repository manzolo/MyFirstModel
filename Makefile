.PHONY: help english test test-pytorch serve check-page expected figures

help: ## Show this help
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | sed -E 's/:.*## /\t/'

english: ## Make the English programs and pictures (en/) from the Italian ones
	python3 tools/english.py

test: ## Known results for every lesson and for the page renderer, then prove the tests catch broken lessons
	python3 tools/english.py --check
	python3 -m unittest -q tests.test_lessons
	python3 tests/mutants.py
	node --test --test-reporter=dot tests/site.test.mjs

test-pytorch: ## Test the PyTorch chapter (needs .venv with torch)
	.venv/bin/python -m unittest -q tests.test_pytorch

serve: ## Serve the page at http://localhost:8000 (the lessons, runnable in the browser)
	python3 tools/serve.py 8000

expected: ## Paste the real output of every command into the boxes of the lesson pages
	python3 tools/fill-expected.py

expected-pytorch: ## The same for the PyTorch chapter (trains the models again, needs .venv)
	python3 tools/fill-expected.py --pytorch

figures: ## Redraw the pictures of the lessons
	python3 tools/figures.py

check-page: ## Open the page in headless Chrome, run every step, compare with the terminal (needs the network)
	@for part in it en rest; do node tools/check-page.mjs --only $$part > /tmp/mfm-check-$$part.log 2>&1 & done; wait; \
	 grep -hv '^ok' /tmp/mfm-check-*.log; test "$$(grep -l '^all checks passed' /tmp/mfm-check-*.log | wc -l)" = 3

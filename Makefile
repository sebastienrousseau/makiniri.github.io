# SPDX-License-Identifier: GPL-3.0-or-later
# The single gate: `make check` runs every check CI runs.
.PHONY: build check html contrast content skeletonic ssg-pin a11y lighthouse clean help

help: ## List the tasks
	@grep -hE '^[a-z0-9-]+:.*## ' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  %-11s %s\n", $$1, $$2}'

build: ## Build dist/ with the pinned ssg, then the post-build step
	@command -v ssg >/dev/null 2>&1 || { echo "ssg required: mise install (pinned in mise.toml)"; exit 1; }
	rm -rf public
	ssg build --content content --template templates --output public
	python3 scripts/post-build.py

check: build html contrast content skeletonic ssg-pin ## Build, then every static check
	@echo "make check: all gates passed"

html: ## Validate the built HTML
	npm run check:html

contrast: ## Every text colour pair clears WCAG AAA
	python3 scripts/contrast.py

content: ## Titles, descriptions, headings, links and images on every page
	python3 scripts/check-content.py

skeletonic: ## static/skeletonic.min.css is the latest published Skeletonic
	bash scripts/check-skeletonic.sh

ssg-pin: ## The ssg pin is the latest release and built dist/
	python3 scripts/check-ssg-pin.py

a11y: ## axe-core over every page, in Chrome (needs a local server on 8099)
	npm run check:a11y -- http://localhost:8099 dist

lighthouse: ## Lighthouse floors, in Chrome (needs a local server on 8099)
	npm run check:lighthouse -- http://localhost:8099

clean: ## Remove build output
	rm -rf public dist

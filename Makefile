.PHONY: help clean test install init cli today inputs reports mypy pytest
.DEFAULT_GOAL := today

.PRECIOUS: src/day_%.py inputs/day_%.txt

CURRENT_YEAR=2026
CURRENT_DAY=$(shell date +%d)
COOKIEFILE=cookies.txt

PYTHON_VERSION?=3.14
UV:=$(shell command -v uv 2>/dev/null || echo $(HOME)/.cargo/bin/uv)
VENV=.venv
BIN=$(VENV)/bin

HOOKS=.git/hooks/pre-commit
REQS=$(shell python3 -c 'import tomllib;[print(f"requirements.{k}.txt") for k in tomllib.load(open("pyproject.toml", "rb"))["project"]["optional-dependencies"].keys()]')

ALLDAYS=$(wildcard src/day_*.py)
ALLINPUTS=$(patsubst src/%.py,inputs/%.txt,$(ALLDAYS))
PTW=$(BIN)/ptw --runner "$(BIN)/pytest --testmon" --onfail "notify-send \"Failed\"" --onpass "notify-send \"Passed\""

help: ## Display this help
	@grep -E '^[a-zA-Z_%-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-30s\033[0m %s\n", $$1, $$2}'

## -- Environment

$(UV):
	@echo "uv not found, install it with: curl -LsSf https://astral.sh/uv/install.sh | sh"
	@false

requirements.%.txt: pyproject.toml | $(UV)
	@echo "Building $@"
	$(UV) pip compile --quiet --generate-hashes --python-version $(PYTHON_VERSION) --extra $* $< -o $@

requirements.txt: pyproject.toml | $(UV)
	@echo "Building $@"
	$(UV) pip compile --quiet --generate-hashes --python-version $(PYTHON_VERSION) $< -o $@

$(VENV): | $(UV)
	$(UV) venv --python $(PYTHON_VERSION) $@

$(VENV)/.synced: requirements.txt $(REQS) | $(VENV)
	@echo "Installing $^"
	$(UV) pip sync --python $(BIN)/python $^
	@touch $@

.envrc:
	@echo "Setting up .envrc then stopping"
	@echo 'export VIRTUAL_ENV="$$PWD/$(VENV)"' > $@
	@echo 'PATH_add $(BIN)' >> $@
	@echo "Run 'direnv allow' and then run make again"
	@false

.git:
	git init

$(HOOKS): $(VENV)/.synced .pre-commit-config.yaml | .git
	$(BIN)/pre-commit install

install: $(VENV)/.synced ## Install requirements

init: .envrc install $(HOOKS) ## Initialise an environment

clean: ## Remove all build files
	find . -name '*.pyc' -not -path './$(VENV)/*' -delete
	find . -type d -name '__pycache__' -not -path './$(VENV)/*' -prune -exec rm -rf {} +
	find . -type d -name '*.egg-info' -not -path './$(VENV)/*' -prune -exec rm -rf {} +
	rm -rf .pytest_cache .testmondata* .mypy_cache report

## -- Advent of Code

$(COOKIEFILE):
	@echo "Please visit https://adventofcode.com, login and copy the session cookie to $@"
	@echo "format: session=xxxxxxxxxxxxxxxxx"
	@false

inputs/day_%.txt: | $(COOKIEFILE)
	curl --fail -s -L \
		-H 'User-Agent: Makefile - curl : bengosney@googlemail.com' \
		--cookie "$$(cat $(COOKIEFILE))" \
		-o $@ https://adventofcode.com/$(CURRENT_YEAR)/day/$(shell echo $* | sed 's/^0*//')/input

inputs: $(ALLINPUTS) ## Download inputs for every day with a solution file

src/day_%.py:
	cp template.py.template $@

src/aoc.py: $(ALLDAYS) | $(VENV)/.synced
	$(BIN)/cog -cr $@

pytest.ini: # this is a hack, otherwise ptw will try to read toml and fail
	touch $@

mypy: $(ALLDAYS) | $(VENV)/.synced ## Type check all days
	$(BIN)/mypy --check-untyped-defs $^

pytest: $(VENV)/.synced ## Run all tests once
	$(BIN)/pytest src/*.py || [ $$? -eq 5 ] # exit code 5 means no tests collected yet

test: $(VENV)/.synced pytest.ini ## Watch and test all days
	$(PTW) src/day_*.py

day_%: $(VENV)/.synced src/day_%.py inputs/day_%.txt pytest.ini ## Set up a day and start the test watcher
	$(PTW) src/$@.py

today: day_$(CURRENT_DAY) ## Set up today and start the test watcher

cli: src/aoc.py $(VENV)/.synced ## Install the advent-of-code CLI
	$(UV) pip install --python $(BIN)/python -e .

report/day_%.html: src/day_%.py inputs/day_%.txt | $(VENV)/.synced
	$(BIN)/specialist --output report --targets $< -m pytest $<

reports: $(patsubst src/day_%.py,report/day_%.html,$(ALLDAYS)) ## Build specialist reports for all days

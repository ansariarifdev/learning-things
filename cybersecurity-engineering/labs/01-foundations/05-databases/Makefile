PYTHON ?= python3

.PHONY: test demo clean

test:
	$(PYTHON) -m unittest discover -s tests -v

demo:
	$(PYTHON) -m src.demo

clean:
	rm -rf __pycache__ src/__pycache__ tests/__pycache__ .pytest_cache

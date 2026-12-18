.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1602 demo
grafico:
	./bin/ara1602 grafico assets/grafico.svg
serve:
	./bin/ara1602 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1602 grafico /tmp/ara1602-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1602-grafico-check.svg
	./bin/ara1602 demo > /dev/null
	./bin/ara1602 build exemplo/molecula.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +

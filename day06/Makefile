#all: input.svg

%.svg: %.dot
	neato -Tsvg $< > $@

%.dot: %.txt make_dot.py
	python make_dot.py $< > $@

clean:
	rm -f *~
	rm -f *.svg

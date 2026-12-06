#all: input.svg

%.svg: %.dot
	neato -Tsvg $< > $@

clean:
	rm -f *~
	rm -f *.svg

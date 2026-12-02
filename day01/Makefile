C = /usr/bin/cc
CPP = /usr/bin/c++
INCLDIRS =
LIBDIRS =
LIBS =
CFLAGS = -Wall -O3 $(INCLDIRS)
CPPFLAGS = -std=c++23 -Wall -O3 $(INCLDIRS)
CPPOBJECTS = dusty_shed.o
COBJECTS = dusty_shed_c.o

all: dusty_shed dusty_shed_c

%.o: %.cpp
	$(CPP) $(CPPFLAGS) -c $<

%.o: %.c
	$(C) $(CFLAGS) -c $<

dusty_shed: $(CPPOBJECTS)
	$(CPP) -o $@ $(CPPOBJECTS) $(LIBDIRS) $(LIBS)

dusty_shed_c: $(COBJECTS)
	$(C) -o $@ $(COBJECTS) $(LIBDIRS) $(LIBS)

clean:
	rm -f *~
	rm -f *.o
	rm -f dusty_shed dusty_shed_c

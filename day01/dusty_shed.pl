#!/usr/bin/env perl
use v5.44;
use List::Util qw(product);

my %c;
while (<<>>) {
    chomp;
    $c{$_}++;
}

my @ids = sort {$c{$a} <=> $c{$b}} keys %c;

say 'Part 1: ', product(@ids[-3..-1]);
say 'Part 2: ', product(@ids[0..2]);

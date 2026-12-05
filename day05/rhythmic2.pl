#!/usr/bin/env perl
use v5.44;
use List::Util qw(sum);

package Fancy;

sub new($package) {
    my $self = {};
    bless $self, $package;
    $self->{display} = 0;
    $self->{buttons} = ();

    return $self;
}

sub add_append($self, $val) {
    push @{$self->{buttons}}, sub { my $tmp = $self->{display} * 10 + $val; $self->{display} = $tmp if $tmp < 10000; };
}

sub add_mult($self, $val) {
    push @{$self->{buttons}}, sub { my $tmp = $self->{display} * $val; $self->{display} = $tmp if $tmp < 10000; };
}

sub add_div($self, $val) {
    push @{$self->{buttons}}, sub { $self->{display} = int($self->{display} / $val) };
}

sub add_replace($self, $d1, $d2) {
    push @{$self->{buttons}}, sub { $self->{display} =~ s/$d1/$d2/g };
}

sub add_oct($self) {
    push @{$self->{buttons}}, sub { my $tmp = sprintf "%o", $self->{display}; $self->{display} = $tmp if $tmp < 10000; };
}

sub add_bksp($self) {
    push @{$self->{buttons}}, sub { $self->{display} = int($self->{display} / 10) };
}

sub num_buttons($self) {
    return scalar $self->{buttons}->@*;
}

sub buttons($self) {
    return $self->{buttons};
}

sub display($self) {
    return $self->{display};
}

sub set_display($self, $val) {
    $self->{display} = $val;
}

package main;

my $microwave = Fancy->new();
while (<<>>) {
    chomp;
    my @buttons = split ' ';
    for my $button (@buttons) {
        my $cmd = substr $button, 1, -1;
        my @c = split //, $cmd;
        if ($c[0] eq '*') {
            $microwave->add_mult($c[1]);
        } elsif ($c[0] eq '/') {
            $microwave->add_div($c[1]);
        } elsif (substr($cmd, 1, 2) eq '->') {
            $microwave->add_replace($c[0], $c[3]);
        } elsif ($cmd eq 'oct') {
            $microwave->add_oct();
        } elsif ($cmd eq 'bksp') {
            $microwave->add_bksp();
        } else {
            $microwave->add_append($c[0]);
        }
    }
}

my %numbers;
my $buttons = $microwave->buttons;
my @stack = (0);
while (@stack) {
    my $val = pop @stack;
    $numbers{$val} = 1;
    for my $i (0..$microwave->num_buttons - 1) {
        $microwave->set_display($val);
        $buttons->[$i]();
        push @stack, $microwave->display unless defined $numbers{$microwave->display};
    }
}

say "Part 2: ", sum(keys %numbers);

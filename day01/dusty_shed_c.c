/* -*- lexical-binding: t; -*- */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <errno.h>

struct counter {
    int id;
    int count;
};

static int compare_counts(const void *p1, const void *p2) {
    struct counter *c1 = (struct counter *) p1;
    struct counter *c2 = (struct counter *) p2;
    if (c1->count < c2->count)
        return -1;
    else if (c1->count == c2->count)
        return 0;
    else
        return 1;
}

int mult3(const struct counter *p, const int idx) {
    int prod = 1;
    for (int i = idx; i < idx + 3; i++)
        prod *= p[i].id;
    return prod;
}
            
int main(int argc, char *argv[]) {
    if (argc != 2) {
        puts("Usage: dusty_shed_c <input_file>");
        exit(0);
    }

    char *fname = argv[1];
    FILE *fp;
    if ((fp = fopen(fname, "r")) == NULL) {
        perror(fname);
        exit(errno);
    }

    /* keep track of the id counts in a big sparse array */
    const int SIZE=1000;
    int counts[SIZE];
    char line[10];
    memset(counts, 0, sizeof(counts));
    while (fgets(line, sizeof(line), fp))
        counts[atoi(line)]++;

    /* Count how many non-zero counts there are */
    int num_used = 0;
    for (int i = 0; i < SIZE; i++)
        if (counts[i] > 0)
            num_used++;

    /* make an array of the IDs and their counts */
    struct counter *counters = (struct counter *) calloc(sizeof(struct counter), num_used);
    for (int i = 0, j = 0; i < SIZE; i++)
        if (counts[i] > 0) {
            counters[j].id = i;
            counters[j].count = counts[i];
            j++;
        }

    qsort(counters, num_used, sizeof(struct counter), compare_counts);

    printf("Part 1: %d\n", mult3(counters, num_used-3));
    printf("Part 2: %d\n", mult3(counters, 0));
}

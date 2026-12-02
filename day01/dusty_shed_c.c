/* -*- lexical-binding: t; -*- */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <errno.h>

struct node {
    int id;
    int count;
    struct node *left;
    struct node *right;
};

struct counter {
    int id;
    int count;
};

struct node *new_node(const int id) {
    struct node *n = (struct node *) malloc(sizeof(struct node));
    n->id = id;
    n->count = 1;
    n->left = NULL;
    n->right = NULL;
    return n;
}

void update(struct node *n, const int id) {
    while (n->id != id) {
        if (id < n->id) {
            if (n->left) {
                n = n->left;
            } else {
                n->left = new_node(id);
                return;
            }
        } else {
            if (n->right) {
                n = n->right;
            } else {
                n->right = new_node(id);
                return;
            }
        }
    }
    n->count++;
}

const int num_nodes(const struct node *head) {
    if (head == NULL)
        return 0;
    else if (head->id == 0)
        return num_nodes(head->left) + num_nodes(head->right);
    else
        return num_nodes(head->left) + num_nodes(head->right) + 1;
}

void print_tree(const struct node *head) {
    if (head->left)
        print_tree(head->left);
    if (head->id != 0)
        printf("%d %d\n", head->id, head->count);
    if (head->right)
        print_tree(head->right);
}              

int main(int argc, char *argv[]) {
    if (argc != 2) {
        puts("Usage: dusty_shed_c <input_file>");
        exit(0);
    }

    char *fname = argv[1];
    FILE *fp;
    struct node *head = (struct node *) malloc(sizeof(struct node));
    head->id = 0;
    head->count = 0;
    head->left = NULL;
    head->right = NULL;
    
    if ((fp = fopen(fname, "r")) == NULL) {
        perror(fname);
        exit(errno);
    }

    char line[10];
    while (fgets(line, sizeof(line), fp))
        update(head, atoi(line));

    print_tree(head);
    printf("%d\n", num_nodes(head));
    struct counter *vec = (struct counter *) calloc(num_nodes(head), sizeof(struct counter));
    tree_to_vec(head, vec);
    for (int i = 0; i < num_nodes(head); i++) {
        printf("%d: %d %d\n", i, vec[i].id, vec[id].count);
    }
}

#include <stdlib.h>
#include <iostream>
#include <fstream>
#include <errno.h>
#include <string>
#include <map>
#include <vector>
#include <algorithm>

using namespace std;

int main(int argc, char *argv[]) {
    const string fname = argv[1];
    map<int, int> counts;

    ifstream infile(fname);
    if (!infile) {
        perror(fname.c_str());
        exit(errno);
    }

    string line;
    while (!infile.eof()) {
        getline(infile, line);
        if (line.size() < 2)
            continue;
        counts[stoi(line)]++;
    }

    // copy the map to a vector of pairs so we can sort it
    vector<pair<int, int>> vec(counts.begin(), counts.end());
    sort(vec.begin(), vec.end(), [](const auto& a, const auto& b) {
        return a.second > b.second;
    });

    const int part1 = vec[0].first * vec[1].first * vec[2].first;
    cout << "Part 1: " << part1 << endl;

    const auto idx = vec.size() - 3;
    const int part2 = vec[idx].first * vec[idx+1].first * vec[idx+2].first;
    cout << "Part 2: " << part2 << endl;
}

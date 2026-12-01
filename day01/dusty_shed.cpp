#include <stdlib.h>
#include <iostream>
#include <fstream>
#include <errno.h>
#include <string>
#include <map>
#include <vector>
#include <algorithm>
#include <numeric>

using namespace std;

int main(int argc, char *argv[]) {
    if (argc < 2) {
        cout << "Usage: dusty_shed <input_file>" << endl;
        exit(0);
    }

    const string fname = argv[1];
    map<int, int> counts;

    ifstream infile(fname);
    if (!infile) {
        perror(fname.c_str());
        exit(errno);
    }

    string line;
    while (getline(infile, line))
        counts[stoi(line)]++;

    // copy the map to a vector of pairs so we can sort it
    vector<pair<int, int>> vec(counts.begin(), counts.end());
    sort(vec.begin(), vec.end(), [](const auto& a, const auto& b) {
        return a.second > b.second;
    });

    cout << "Part 1: " << accumulate(vec.begin(), vec.begin()+3, 1, [](const auto acc, const auto& p) {return acc * p.first;}) << endl;
    cout << "Part 2: " << accumulate(vec.end()-3, vec.end(), 1, [](const auto acc, const auto& p) {return acc * p.first;}) << endl;
}

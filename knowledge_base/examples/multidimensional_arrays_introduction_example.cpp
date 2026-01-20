// This program demonstrates the creation and initialization of a 2D array in C++.
#include <iostream>
using namespace std;

int main() {
    // Declare a 2x3 integer array
    int matrix[2][3] = {{1, 2, 3}, {4, 5, 6}};

    // Output each element of the matrix
    for (int i = 0; i < 2; i++) {
        for (int j = 0; j < 3; j++) {
            cout << "Element at matrix[" << i << "][" << j << "] = " << matrix[i][j] << endl;
        }
    }

    return 0;
}
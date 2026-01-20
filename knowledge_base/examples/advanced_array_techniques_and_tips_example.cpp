// This example demonstrates the use of multi-dimensional arrays and element manipulation

#include <iostream>
using namespace std;

int main() {
    // Define a 2D array
    int matrix[3][3] = {{1, 0, 0}, {0, 1, 0}, {0, 0, 1}};

    // Display original matrix - Identity Matrix
    cout << "Original matrix:" << endl;
    for (int i = 0; i < 3; i++) {
        for (int j = 0; j < 3; j++) {
            cout << matrix[i][j] << " ";
        }
        cout << endl;
    }

    // Modify the matrix - Increment diagonal elements by 1
    for (int i = 0; i < 3; i++) {
        matrix[i][i] += 1;
    }

    // Display modified matrix
    cout << "Modified matrix:" << endl;
    for (int i = 0; i < 3; i++) {
        for (int j = 0; j < 3; j++) {
            cout << matrix[i][j] << " ";
        }
        cout << endl;
    }

    return 0;
}
// Define a 10x10 two-dimensional array and initialize with an identity matrix
#include <iostream>
using namespace std;

int main() {
    int identityMatrix[10][10]; // creating a 2D array of 10x10

    // Initializing the matrix to form an identity matrix
    for (int i = 0; i < 10; i++) {
        for (int j = 0; j < 10; j++) {
            // Set 1 on the diagonal and 0 elsewhere
            if (i == j)
                identityMatrix[i][j] = 1;
            else
                identityMatrix[i][j] = 0;
        }
    }

    // Display the matrix
    for (int i = 0; i < 10; i++) {
        for (int j = 0; j < 10; j++) {
            cout << identityMatrix[i][j] << ' ';
        }
        cout << endl; // New line for each row
    }

    return 0;
}
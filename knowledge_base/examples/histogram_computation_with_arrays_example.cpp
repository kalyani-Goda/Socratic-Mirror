/**
 * This code demonstrates how to compute a simple histogram
 * where data values are attendance percentages and bins are
 * decade percentages from 0 to 100.
 */

#include <iostream>
using namespace std;

int main() {
    int attendance[345]; // Data storage for attendance percentages
    int histogram[11] = {0}; // Histogram bins, initialized to 0

    // Simulating input for attendance
    for(int i = 0; i < 345; i++) {
        cin >> attendance[i]; // Each student's attendance percentage
    }

    // Compute histogram
    for(int i = 0; i < 345; i++) {
        int index = static_cast<int>(attendance[i] / 10); // Determine the bin
        histogram[index]++; // Increment the appropriate bin
    }

    // Output histogram
    for(int i = 0; i < 11; i++) {
        cout << i*10 << "-%" << (i*10)+9 << ": " << histogram[i] << endl;
    }

    return 0;
}
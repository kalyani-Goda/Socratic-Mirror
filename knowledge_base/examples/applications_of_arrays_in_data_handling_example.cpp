// This C++ example demonstrates the use of an array to store and manipulate data for pressure measurements

#include <iostream>
using namespace std;

int main() {
    const int SIZE = 1000; // Size of the array
    double pressure[SIZE]; // Array to store pressure data

    // Data input: Reading pressure values into the array
    cout << "Enter pressure values:" << endl;
    for(int i = 0; i < SIZE; i++) {
        cin >> pressure[i];
    }

    // Data processing: Calculating average pressure
    double sum = 0;
    for(int i = 0; i < SIZE; i++) {
        sum += pressure[i];
    }
    double average = sum / SIZE;
    cout << "Average pressure: " << average << endl;

    // Data output: Display the first 10 pressure values
    cout << "First 10 pressure values:" << endl;
    for(int i = 0; i < 10; i++) {
        cout << pressure[i] << endl;
    }

    return 0;
}
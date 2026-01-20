// Example program demonstrating reading and writing data in an array
#include <iostream>
using namespace std;

int main() {
    int arraySize = 5;
    int numbers[arraySize]; // Declares an array of 5 integers

    // Writing data to the array using a loop
    for(int i = 0; i < arraySize; i++) {
        cout << "Enter number for element " << i << ": ";
        cin >> numbers[i]; // Reading input directly into the array element
    }

    // Reading data from the array and displaying it
    cout << "You entered:";
    for(int i = 0; i < arraySize; i++) {
        cout << " " << numbers[i];
    }
    cout << endl;

    return 0;
}
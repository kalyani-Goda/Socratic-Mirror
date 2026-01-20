// Example: Initialize and print an array of integers representing student marks out of 100

#include <iostream>
using namespace std;

int main() {
    int studentMarks[5] = {88, 76, 90, 85, 95}; // Initializing an array of 5 integers

    // Loop through the array and print each element
    for(int i = 0; i < 5; i++) {
        cout << "Student " << (i+1) << ": Marks = " << studentMarks[i] << endl;
    }

    return 0;
}

/* This simple program demonstrates how to declare an array, initialize it,
   and access its elements through a loop. Each element is accessed via its index.
   This forms the basis for more complex operations you might perform on arrays. */
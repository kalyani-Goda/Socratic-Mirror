// This program demonstrates the use of vectors for dynamic array allocation in C++
#include <iostream>
#include <vector>

using namespace std;

int main() {
    // Create a vector to store integers
    vector<int> vec;

    // Add elements to the vector
    vec.push_back(10);
    vec.push_back(20);
    vec.push_back(30);

    // Iterate over the vector using indices similar to an array
    for(int i = 0; i < vec.size(); i++) {
        cout << 'Element at index ' << i << ' is ' << vec[i] << endl;
    }

    // Vectors handle resizing automatically
    // Here's how you might add another element
    vec.push_back(40);
    cout << 'Fourth element is ' << vec[3] << endl; // Access like traditional array

    return 0;
}
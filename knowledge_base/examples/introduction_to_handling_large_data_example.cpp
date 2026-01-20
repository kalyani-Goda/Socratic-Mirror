/*
This example demonstrates how to declare an array, initialize its elements,
and access them to perform a simple computation such as calculating the average pressure.
*/

#include <iostream>
using namespace std;

int main() {
    // Define an array with 1000 elements to store pressure values
    double pressure[1000];

    // Initialize pressure values using a for loop
    for(int i = 0; i < 1000; i++) {
        pressure[i] = i * 0.5; // Simple initialization (assume some values)
    }

    // Calculate the average pressure
    double averagePressure = 0;
    for(int i = 0; i < 1000; i++) {
        averagePressure += pressure[i];
    }
    averagePressure /= 1000;

    // Output the average pressure
    cout << "Average Pressure: " << averagePressure << endl;

    return 0;
}
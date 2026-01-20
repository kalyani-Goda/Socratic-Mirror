// Example to demonstrate the management of a taxi dispatch system using arrays

#include <iostream>
using namespace std;

// Assume a maximum of 500 taxis can wait in queue at any time
const int MAX_TAXIS = 500;
int driverQueue[MAX_TAXIS]; // Array to store driver IDs
int queueLength = 0; // Current number of drivers in the queue

int main() {
    // Command processing loop
    char command;
    while(cin >> command) {
        if(command == 'd') { // Driver arrives
            int driverID;
            cin >> driverID;
            if(queueLength < MAX_TAXIS) { // Check if queue is not full
                driverQueue[queueLength++] = driverID; // Add driver to queue
                cout << "Driver " << driverID << " added to the queue.\n";
            } else {
                cout << "Queue full.\n";
            }
        } else if(command == 'c') { // Customer arrives
            if(queueLength > 0) { // Check if driver is available
                cout << "Assigning Driver " << driverQueue[0] << " to customer.\n";
                // Shift the queue to remove assigned driver
                for(int i = 1; i < queueLength; i++) {
                    driverQueue[i - 1] = driverQueue[i];
                }
                queueLength--;
            } else {
                cout << "No drivers available. Try again later.\n";
            }
        } else if(command == 'x') { // Exit command
            break;
        } else {
            cout << "Invalid command entered. Please use 'd' for driver, 'c' for customer, or 'x' to exit.\n";
        }
    }
    return 0;
}
// End of program
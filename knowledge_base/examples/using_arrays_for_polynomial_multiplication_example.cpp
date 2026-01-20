// Example program for polynomial multiplication using arrays
#include <iostream>
using namespace std;

int main() {
    // Initialize arrays to store coefficients of polynomials A(x) and B(x)
    double a[11], b[11], c[21];

    // Read coefficients for polynomial A(x)
    cout << "Enter coefficients for polynomial A(x), degree 10: ";
    for(int i = 0; i <= 10; i++) cin >> a[i];

    // Read coefficients for polynomial B(x)
    cout << "Enter coefficients for polynomial B(x), degree 10: ";
    for(int j = 0; j <= 10; j++) cin >> b[j];

    // Initialize product array with zeros
    for(int k = 0; k <= 20; k++) c[k] = 0;

    // Polynomial multiplication logic
    for(int i = 0; i <= 10; i++) {
        for(int j = 0; j <= 10; j++) {
            c[i+j] += a[i] * b[j]; // Multiply and add result to correct position
        }
    }

    // Output the resulting polynomial coefficients
    cout << "Resulting coefficients of polynomial C(x) = A(x) * B(x):\n";
    for(int k = 0; k <= 20; k++) {
        cout << c[k] << ' ';
    }
    cout << endl;

    return 0;
}
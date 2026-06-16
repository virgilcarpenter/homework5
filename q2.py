# hw5_q2.py

def kToF(k):
    # This function takes Kelvin (k), does the math, and returns Fahrenheit
    fahrenheit = (k - 273.15) * (9 / 5) + 32
    return fahrenheit

def main():
    print("Kelvin to Fahrenheit Conversion Table")
    print("-------------------------------------")
    print("Kelvin\t\tFahrenheit")
    print("-------------------------------------")
    
    # Loop from 0 to 300, jumping by 20 each time
    # We use 301 so that 300 is included in the loop
    for kelvin in range(0, 301, 20):
        # Call the function to get the Fahrenheit value
        fahr = kToF(kelvin)
        
        # \t is a tab stop, which keeps our columns lined up neatly
        print(f"{kelvin}K\t\t{fahr:.2f}°F")

if __name__ == "__main__":
    main()
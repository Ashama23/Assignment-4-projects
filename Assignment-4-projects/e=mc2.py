def main():
    SPEED_OF_LIGHT = 299792458
    mass_str = input("Enter kilos of mass: ")
    mass_kg = float(mass_str)
    energy = mass_kg * (SPEED_OF_LIGHT ** 2)
    print("\ne = m * C^2...")
    print(f"m = {mass_kg} kg")
    print(f"C = {SPEED_OF_LIGHT} m/s")
    print(f"{energy} joules of energy!")
    

if __name__ == '__main__':
    main()
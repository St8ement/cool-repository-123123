d = int(input('distance: '))
c = 299792.458
au = 149597870.7
ly = 9.461*10**12
ls = (d/c)
a = (d/au)
l = (d/ly)
print(f'Light seconds: {ls:.3e}, Astronomical units: {a:.3e}, Light years: {l:.3e}')
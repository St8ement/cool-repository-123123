a = int(input('bytes: '))
print(f'KB: {(a//1024):.2f}, MB: {(a//(1024**2)):.2f}, GB: {(a//(1024**3)):.2f}')
print(f'GB(disk): {(a//(1000**3)):.2f}')
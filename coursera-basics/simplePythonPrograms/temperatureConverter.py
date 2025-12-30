temperature = int(input('Please enter a number to convert\n'))

def toCelsius():
    resultCelsius = (temperature * 9/5) + 32
    return resultCelsius

def toFarenheit():
    resultFarenheit = (temperature * 5/9) + 32
    return resultFarenheit

def toKelvin():
    resultKelvin = (temperature - 273.15) * 9/5 + 32
    return str(resultKelvin)

print('Temperature in Celsius: ' + str(toCelsius()))
print('Temperature in Farenheit: ' + str(toFarenheit()))
print('Temperature in Kelvin: ' + str(toKelvin()))
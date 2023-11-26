import hashlib
import time
import RPi.GPIO as GPIO
from pyfingerprint.pyfingerprint import PyFingerprint
from pyfingerprint.pyfingerprint import FINGERPRINT_CHARBUFFER1

GPIO_PIN = 24
GPIO.setmode(GPIO.BCM)
GPIO.setup(GPIO_PIN, GPIO.OUT)

# Function to initialize the fingerprint Sensor
def initialize_sensor():
    try:
        return PyFingerprint('/dev/ttyUSB0', 57600, 0xFFFFFFFF, 0x00000000)

    except Exception as e:
        print('The fingerprint sensor could not be initialized!')
        print('Exception message: ' + str(e))
        exit(1)

## Tries to search the finger and calculate hash
def verify_fingerprint(fingerprint_sensor):
    try:
        print('Waiting for finger...')
        ## Wait that finger is read
        while (fingerprint_sensor.readImage() == False ):
            pass

        ## Converts read image to characteristics and stores it in charbuffer 1
        fingerprint_sensor.convertImage(FINGERPRINT_CHARBUFFER1)

        ## Searchs template
        result = fingerprint_sensor.searchTemplate()

        positionNumber = result[0]
        accuracyScore = result[1]

        if ( positionNumber == -1 ):
            print('No match found!')
            return
        
        else:
            print('Found User at position #' + str(positionNumber))
            print('The accuracy score is: ' + str(accuracyScore))
            do_Logic()

    except Exception as e:
        print('Operation failed!')
        print('Exception message: ' + str(e))
        return
    

def do_Logic():
    GPIO.output(GPIO_PIN, GPIO.HIGH)  # Set GPIO pin high
    time.sleep(5)  # Keep the GPIO high for 5 seconds
    GPIO.output(GPIO_PIN, GPIO.LOW)  # Set GPIO pin low
    

if __name__ == '__main__':

    # Initialize fingerprint sensor
    fingerprint_sensor = initialize_sensor()

    if fingerprint_sensor:
        verified_user = verify_fingerprint(fingerprint_sensor)

        GPIO.cleanup()
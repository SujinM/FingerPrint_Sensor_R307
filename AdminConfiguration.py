import os
import configparser
import tempfile
import time
from pyfingerprint.pyfingerprint import PyFingerprint
from pyfingerprint.pyfingerprint import FINGERPRINT_CHARBUFFER1
from pyfingerprint.pyfingerprint import FINGERPRINT_CHARBUFFER2

# Function to initialize the fingerprint Sensor

def initialize_sensor():
    try:
        return PyFingerprint('/dev/ttyUSB0', 57600, 0xFFFFFFFF, 0x00000000)

    except Exception as e:
        print('The fingerprint sensor could not be initialized!')
        print('Exception message: ' + str(e))
        exit(1)

# Function to add a user
def add_user(fingerprint_sensor):
    # Tries to enroll new finger
    try:
        print('Waiting for finger...')
        while (fingerprint_sensor.readImage() == False ):
            pass

        ## Converts read image to characteristics and stores it in charbuffer 1
        fingerprint_sensor.convertImage(FINGERPRINT_CHARBUFFER1)
        ## Checks if finger is already enrolled
        result = fingerprint_sensor.searchTemplate()
        positionNumber = result[0]

        if ( positionNumber >= 0 ):
            print('User already exists at position #' + str(positionNumber))
            #exit(0)
            return

        print('Remove finger...')
        time.sleep(2)

        print('Waiting for same finger again...')

        while (fingerprint_sensor.readImage() == False ):
            pass

         ## Converts read image to characteristics and stores it in charbuffer 2
        fingerprint_sensor.convertImage(FINGERPRINT_CHARBUFFER2)

        ## Compares the charbuffers
        if (fingerprint_sensor.compareCharacteristics() == 0 ):
            raise Exception('Fingers do not match')
        
        ## Creates a template
        fingerprint_sensor.createTemplate()

        ## Saves template at new position number
        positionNumber = fingerprint_sensor.storeTemplate()
        print('User enrolled successfully!')
        print('New template position #' + str(positionNumber))

    except Exception as e:
        print('Operation failed!')
        print('Exception message: ' + str(e))
        #exit(1)
        return


# Function to delete a user
def delete_user(fingerprint_sensor):
    # Tries to delete the template of the finger
    try:
        positionNumber = input('Please enter the template position you want to delete: ')
        positionNumber = int(positionNumber)
        if ( fingerprint_sensor.deleteTemplate(positionNumber) == True ):
            print('User deleted!')
    
    except Exception as e:
        print('Operation failed!')
        print('Exception message: ' + str(e))
        #exit(1)
        return
    
# Function to delete a user
def download_fingerprint(fingerprint_sensor):
    try:
        print('Waiting for finger...')

        ## Wait that finger is read
        while (fingerprint_sensor.readImage() == False ):
            pass

        print('Downloading image (this take a while)...')

        imageDestination =  tempfile.gettempdir() + '/fingerprint.bmp'
        fingerprint_sensor.downloadImage(imageDestination)

        print('The image was saved to "' + imageDestination + '".')

    except Exception as e:
        print('Operation failed!')
        print('Exception message: ' + str(e))
        return
    

# Function to view all users
def view_all_users(fingerprint_sensor):
    return


if __name__ == '__main__':

    # Initialize fingerprint sensor
    fingerprint_sensor = initialize_sensor()

    if fingerprint_sensor:
        password = input('Enter password: ')
        if password != '9510':
            print('Incorrect password. Exiting...')
        else:
            while True:
                # Menu
                print('\n1. Add User\n2. Delete User\n3. View All Users\n4. Exit')
                choice = input('Enter your choice: ')

                if choice == '1':
                    add_user(fingerprint_sensor)
                elif choice == '2':
                    delete_user(fingerprint_sensor)
                elif choice == '3':
                    view_all_users(fingerprint_sensor)
                elif choice == '4':
                    break
                else:
                    print('Invalid choice. Please try again.')
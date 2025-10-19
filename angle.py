import smbus
import time

# Adresse I2C du capteur 9DOF
imu_address = 0x69

# Initialise le bus I2C (le numéro peut varier selon le modèle de Raspberry Pi)
bus = smbus.SMBus(1)

# Active l'accéléromètre en configurant le registre PWR_MGMT_1
bus.write_byte_data(imu_address, 0x6B, 0)

try:
    while True:
        # Lit les données d'accélération sur les trois axes
        # valeur angle (x,z)+acce sur x 
        acc_x = bus.read_byte_data(imu_address, 0x3B)
        # valeur angle (y,z)+acce sur x 
        acc_y = bus.read_byte_data(imu_address, 0x3D)
        # angle deviation normale +acce sur Z
        acc_z = bus.read_byte_data(imu_address, 0x3F)-65
        
        # Combine les valeurs pour obtenir des données signées
        acc_x = acc_x if acc_x < 128 else acc_x - 256
        acc_y = acc_y if acc_y < 128 else acc_y - 256
        acc_z = acc_z if acc_z < 128 else acc_z - 256

        # Affiche les valeurs d'accélération
        print(f"Accélération sur l'axe X: {acc_x}, Y: {acc_y}, Z: {acc_z}")

        # Attends un certain temps avant de lire les données à nouveau
        time.sleep(1)
        
        except KeyboardInterrupt:
    # Arrête le programme proprement si tu appuies sur Ctrl+C
    print("Arrêt du programme")

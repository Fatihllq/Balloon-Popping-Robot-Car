import pygame
import socket
import time


UDP_IP = "10.204.114.107" 
UDP_PORT = 4210


sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
pygame.init()
joystick = pygame.joystick.Joystick(0)
joystick.init()

try:
    while True:
        pygame.event.pump()
        
        # 1. Eksen Okumaları
        sol_tetik = joystick.get_axis(4) 
        sag_tetik = joystick.get_axis(5) 
        yon_cubugu = joystick.get_axis(0) 
        
        
        fren = (sol_tetik + 1.0) / 2.0
        gaz = (sag_tetik + 1.0) / 2.0
        v_y = fren - gaz 
        
       
        if v_y < 0:
            v_y = v_y * 1.5  
        elif v_y > 0:
            v_y = v_y * 0.5 
            
        
        v_x = yon_cubugu * 0.8  
        
        
        if abs(v_x) < 0.1: v_x = 0
        if abs(v_y) < 0.05: v_y = 0
        
       
        v_sol = v_y + v_x
        v_sag = v_y - v_x
        
        
        pwm_sol = max(min(int(v_sag * 255), 255), -255)
        pwm_sag = max(min(int(v_sol* 255), 255), -255)
        
       
        mesaj = f"{pwm_sol},{pwm_sag}"
        sock.sendto(mesaj.encode(), (UDP_IP, UDP_PORT))
        
        time.sleep(0.05) 

except KeyboardInterrupt:
    pygame.quit()
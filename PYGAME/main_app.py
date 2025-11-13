import pygame

pygame.init()

window_lebar = 500
window_panjang = 500
window = pygame.display.set_mode((500,500))

# object game
x = 250
y = 250
width = 20
height = 20
speed = 10

isRun = True

while isRun:
    pygame.time.delay(10)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            isRun = False

    # ambil semua tombol keyboard
    keys = pygame.key.get_pressed()

    # gerak ke kiri
    if keys[pygame.K_LEFT] and x > 0:  # pakai tombol left
        x -= speed

    
    # gerak ke kanan
    if keys[pygame.K_RIGHT] and x < window_lebar-width:  #pakai tombol right
        x += speed

    if keys[pygame.K_DOWN] and y < window_lebar-width:  #pakai tombol down
        y += speed

    if keys[pygame.K_UP] and y > 0:  # pakai tombol up
        y -= speed


    # update tampilan
    window.fill((255,255,255))  # hapus layar jadi putih
    pygame.draw.rect(window, (255,0,0), (x, y, width, height))  # gambar kotak merah
    pygame.display.update()  # refresh tampilan

pygame.quit()

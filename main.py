import asyncio
import pygame

pygame.init()
screen = pygame.display.set_mode((640, 480))
screen_width = 640
screen_height = 480
clock = pygame.time.Clock()

# Declarations
#font1 = pygame.font.Font(None, 64)
#text1 = font1.render('i like eating blue cheese', True, (0, 255, 0))
#text1rect = text1.get_rect()
#text1rect.center = (250, 250)

def loadbg(image_path):
    try:
        background_image = pygame.image.load(f"{image_path}").convert()
        # Optional: Scale image to fit the window size
        background_image = pygame.transform.scale(background_image, (screen_width, screen_height))
    except pygame.error as e:
        print(f"Error loading image: {e}")
        sys.exit()

async def main():
    count = 60
    while count:
        print(f"{count}: Testing")
        loadbg("background.jpg")
        count -= 1
        pygame.display.update()
        await asyncio.sleep(0)
    pygame.quit()

asyncio.run(main())

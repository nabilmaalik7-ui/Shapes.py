import pygame
pygame.init()
screen = pygame.display.set_mode((800,800))
pygame.display.set_caption("Shapes.")
class Circle():
    def __init__(self, color, position, radius):
        self.color = color
        self.position = position
        self.radius = radius
        self.screen = screen
    def draw(self):
        pygame.draw.circle(self.screen, self.color, self.position, self.radius)
    def grow_circle(self, size):
        self.radius += size
        pygame.draw.circle(self.screen, self.color, self.position, self.radius)

shape = Circle("red", (400,400), 5)

            

        
            


        

while True:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            pygame.quit()
        if i.type == pygame.MOUSEBUTTONDOWN:
            shape.draw()
            pygame.display.update()
        elif i.type == pygame.MOUSEBUTTONUP:
            shape.grow_circle(5)
            pygame.display.update()
        elif i.type == pygame.MOUSEMOTION:
            tos = pygame.mouse.get_pos()
            customized_shape = Circle("blue", tos, 5)
            customized_shape.draw()
            pygame.display.update()    

        


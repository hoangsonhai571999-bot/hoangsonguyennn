import pygame
import random
import sys
from enum import Enum

# Khởi tạo Pygame
pygame.init()

# Hằng số
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Màu sắc
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)

# Thiết lập màn hình
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("8-Bit Jumping Game")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)
large_font = pygame.font.Font(None, 72)


class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.width = 40
        self.height = 50
        self.image = pygame.Surface((self.width, self.height))
        self.image.fill(YELLOW)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        # Vật lý
        self.vel_y = 0
        self.vel_x = 0
        self.jump_power = -15
        self.gravity = 0.5
        self.max_fall_speed = 15
        self.is_jumping = False
        
        # Mặt đất (ground level)
        self.ground_level = SCREEN_HEIGHT - 100
    
    def handle_input(self, keys):
        """Xử lý input từ bàn phím"""
        if keys[pygame.K_LEFT]:
            self.vel_x = -7
        elif keys[pygame.K_RIGHT]:
            self.vel_x = 7
        else:
            self.vel_x = 0
        
        # Nhảy
        if keys[pygame.K_SPACE] and not self.is_jumping:
            self.vel_y = self.jump_power
            self.is_jumping = True
    
    def update(self):
        """Cập nhật vị trí nhân vật"""
        # Áp dụng trọng lực
        self.vel_y += self.gravity
        if self.vel_y > self.max_fall_speed:
            self.vel_y = self.max_fall_speed
        
        # Cập nhật vị trí
        self.rect.y += self.vel_y
        self.rect.x += self.vel_x
        
        # Kiểm tra va chạm với mặt đất
        if self.rect.bottom >= self.ground_level:
            self.rect.bottom = self.ground_level
            self.vel_y = 0
            self.is_jumping = False
        
        # Giới hạn không vượt quá viền trái phải
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
    
    def draw(self, surface):
        """Vẽ nhân vật"""
        surface.blit(self.image, self.rect)


class Obstacle(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height):
        super().__init__()
        self.width = width
        self.height = height
        self.image = pygame.Surface((width, height))
        self.image.fill(RED)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.vel_x = -5
    
    def update(self):
        """Cập nhật vị trí chướng ngại vật"""
        self.rect.x += self.vel_x
    
    def is_off_screen(self):
        """Kiểm tra chướng ngại vật đã ra khỏi màn hình"""
        return self.rect.right < 0
    
    def draw(self, surface):
        """Vẽ chướng ngại vật"""
        surface.blit(self.image, self.rect)


class Game:
    def __init__(self):
        self.player = Player(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 150)
        self.obstacles = []
        self.score = 0
        self.game_over = False
        self.spawn_timer = 0
        self.spawn_interval = 80  # Spawn chướng ngại vật mỗi 80 frame
    
    def spawn_obstacle(self):
        """Tạo chướng ngại vật mới"""
        obstacle_height = random.randint(30, 60)
        obstacle_width = random.randint(30, 60)
        y = self.player.ground_level - obstacle_height
        obstacle = Obstacle(SCREEN_WIDTH, y, obstacle_width, obstacle_height)
        self.obstacles.append(obstacle)
    
    def handle_input(self):
        """Xử lý input"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r and self.game_over:
                    self.__init__()  # Reset game
        
        if not self.game_over:
            keys = pygame.key.get_pressed()
            self.player.handle_input(keys)
        
        return True
    
    def update(self):
        """Cập nhật game logic"""
        if self.game_over:
            return
        
        # Cập nhật nhân vật
        self.player.update()
        
        # Spawn chướng ngại vật
        self.spawn_timer += 1
        if self.spawn_timer >= self.spawn_interval:
            self.spawn_obstacle()
            self.spawn_timer = 0
            # Tăng độ khó
            if self.spawn_interval > 40:
                self.spawn_interval -= 1
        
        # Cập nhật chướng ngại vật
        for obstacle in self.obstacles[:]:
            obstacle.update()
            
            # Kiểm tra va chạm với nhân vật
            if self.player.rect.colliderect(obstacle.rect):
                self.game_over = True
            
            # Xóa chướng ngại vật ra khỏi màn hình
            if obstacle.is_off_screen():
                self.obstacles.remove(obstacle)
                self.score += 10
    
    def draw(self):
        """Vẽ game"""
        screen.fill(BLUE)
        
        # Vẽ mặt đất
        pygame.draw.line(screen, GREEN, (0, self.player.ground_level), 
                        (SCREEN_WIDTH, self.player.ground_level), 5)
        
        # Vẽ nhân vật
        self.player.draw(screen)
        
        # Vẽ chướng ngại vật
        for obstacle in self.obstacles:
            obstacle.draw(screen)
        
        # Vẽ điểm số
        score_text = font.render(f"Score: {self.score}", True, WHITE)
        screen.blit(score_text, (10, 10))
        
        # Vẽ thông báo game over
        if self.game_over:
            game_over_text = large_font.render("GAME OVER!", True, RED)
            restart_text = font.render("Press R to Restart", True, WHITE)
            
            text_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
            restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
            
            # Vẽ nền cho văn bản
            pygame.draw.rect(screen, BLACK, text_rect.inflate(20, 20))
            pygame.draw.rect(screen, BLACK, restart_rect.inflate(20, 20))
            
            screen.blit(game_over_text, text_rect)
            screen.blit(restart_text, restart_rect)
        
        pygame.display.flip()
    
    def run(self):
        """Vòng lặp chính của game"""
        running = True
        while running:
            running = self.handle_input()
            self.update()
            self.draw()
            clock.tick(FPS)
        
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    game = Game()
    game.run()

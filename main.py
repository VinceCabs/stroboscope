# create stroboscope effect with varying frequency on screen
import pygame
import time

# Initialize pygame
pygame.init()

# Set screen dimensions and create a window
screen_width, screen_height = 800, 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Stroboscope Effect")

# Define colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)


# Function to calculate the delay based on frequency
def calculate_delay(frequency):
    return 1 / (2 * frequency)


# Main function to run the stroboscope effect
def stroboscope():
    running = True
    clock = pygame.time.Clock()

    # Initial frequency in Hz
    frequency = 1.0

    # Time to toggle between black and white
    toggle_time = calculate_delay(frequency)
    last_toggle = time.time()
    color = BLACK

    # Font for displaying frequency
    font = pygame.font.Font(None, 36)

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            # Adjust frequency with keyboard input
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    frequency = min(frequency + 1, 60.0)  # Cap frequency at 10 Hz
                elif event.key == pygame.K_DOWN:
                    frequency = max(frequency - 1, 0.1)  # Minimum frequency at 0.1 Hz

                toggle_time = calculate_delay(frequency)

        # Toggle color based on time
        current_time = time.time()
        if current_time - last_toggle >= toggle_time:
            color = WHITE if color == BLACK else BLACK
            last_toggle = current_time

        # Fill the screen with the current color
        screen.fill(color)

        # Render and display the frequency
        frequency_text = font.render(
            f"Frequency: {frequency:.1f} Hz", True, WHITE if color == BLACK else BLACK
        )
        text_rect = frequency_text.get_rect()
        text_rect.bottomright = (screen_width - 10, screen_height - 10)
        screen.blit(frequency_text, text_rect)

        pygame.display.flip()

        # Cap the frame rate
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    stroboscope()

from PIL import Image, ImageDraw
import random
import os


def main():
    width, height = 500, 500
    # Create a new RGB image
    img = Image.new('RGB', (width, height))
    draw = ImageDraw.Draw(img)

    # Bright vertical gradient background
    for y in range(height):
        r = int(255 * (y / height))          # from 0 to 255
        g = int(255 * (1 - y / height))      # from 255 to 0
        b = 128                               # constant medium blue
        draw.line([(0, y), (width, y)], fill=(r, g, b))

    # Random colorful circles on top of the gradient
    for _ in range(100):
        radius = random.randint(10, 50)
        x = random.randint(0, width)
        y = random.randint(0, height)
        color = (
            random.randint(0, 255),
            random.randint(0, 255),
            random.randint(0, 255)
        )
        bbox = [x - radius, y - radius, x + radius, y + radius]
        draw.ellipse(bbox, fill=color)

    # Save the image in the project folder
    img.save('colors.png')


if __name__ == '__main__':
    main()

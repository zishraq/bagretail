from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from core.models import Category, Brand, Product
import requests
import random


class Command(BaseCommand):
    help = 'Adds demo images to products, categories, and brands using Unsplash'

    def handle(self, *args, **options):
        self.stdout.write('Adding demo images to make the website look professional...\n')

        # Unsplash collections for different types of bags
        # These are curated collections of bag-related images
        bag_images = {
            'travel': [
                'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=800&h=600&fit=crop',  # Suitcase
                'https://images.unsplash.com/photo-1565026057447-bc90a3dceb87?w=800&h=600&fit=crop',  # Travel bags
                'https://images.unsplash.com/photo-1581605405669-fcdf81165afa?w=800&h=600&fit=crop',  # Luggage
            ],
            'backpack': [
                'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=800&h=600&fit=crop',  # Backpack
                'https://images.unsplash.com/photo-1622260614153-03223fb72052?w=800&h=600&fit=crop',  # School bag
                'https://images.unsplash.com/photo-1581605405669-fcdf81165afa?w=800&h=600&fit=crop',  # Backpacks
            ],
            'laptop': [
                'https://images.unsplash.com/photo-1548036328-c9fa89d128fa?w=800&h=600&fit=crop',  # Laptop bag
                'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=800&h=600&fit=crop',  # Business bag
            ],
            'fashion': [
                'https://images.unsplash.com/photo-1594633313593-bab3825d0caf?w=800&h=600&fit=crop',  # Fashion bag
                'https://images.unsplash.com/photo-1548036328-c9fa89d128fa?w=800&h=600&fit=crop',  # Handbag
                'https://images.unsplash.com/photo-1590874103328-eac38a683ce7?w=800&h=600&fit=crop',  # Designer bag
            ],
            'briefcase': [
                'https://images.unsplash.com/photo-1548036328-c9fa89d128fa?w=800&h=600&fit=crop',  # Briefcase
                'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=800&h=600&fit=crop',  # Professional bag
            ],
            'wallet': [
                'https://images.unsplash.com/photo-1627123424574-724758594e93?w=800&h=600&fit=crop',  # Wallet
                'https://images.unsplash.com/photo-1624823183493-ed5832f48f18?w=800&h=600&fit=crop',  # Leather wallet
            ]
        }

        # Category images
        category_images = {
            'Travel Bags': 'https://images.unsplash.com/photo-1565026057447-bc90a3dceb87?w=400&h=300&fit=crop',
            'School Bags': 'https://images.unsplash.com/photo-1622260614153-03223fb72052?w=400&h=300&fit=crop',
            'Laptop Bags': 'https://images.unsplash.com/photo-1548036328-c9fa89d128fa?w=400&h=300&fit=crop',
            'Briefcases': 'https://images.unsplash.com/photo-1548036328-c9fa89d128fa?w=400&h=300&fit=crop',
            'Fashion Bags': 'https://images.unsplash.com/photo-1594633313593-bab3825d0caf?w=400&h=300&fit=crop',
            'Wallets & Accessories': 'https://images.unsplash.com/photo-1627123424574-724758594e93?w=400&h=300&fit=crop',
        }

        # Brand logos (using placeholder service for brand logos)
        brand_colors = ['FF6B6B', '4ECDC4', '45B7D1', '96CEB4', 'FFEAA7', 'DDA0DD', '98D8C8', 'F7DC6F', 'BB8FCE', '85C1E2']

        # Update categories with images
        self.stdout.write('\nAdding category images...')
        for category in Category.objects.all():
            if category.name in category_images and not category.image:
                try:
                    response = requests.get(category_images[category.name])
                    if response.status_code == 200:
                        category.image.save(
                            f'{category.slug}.jpg',
                            ContentFile(response.content),
                            save=True
                        )
                        self.stdout.write(f'  ✓ Added image for {category.name}')
                except Exception as e:
                    self.stdout.write(f'  ✗ Could not add image for {category.name}: {e}')

        # Update brands with logo placeholders
        self.stdout.write('\nAdding brand logos...')
        for idx, brand in enumerate(Brand.objects.all()):
            if not brand.logo:
                try:
                    color = brand_colors[idx % len(brand_colors)]
                    # Using placeholder service for brand logos
                    logo_url = f'https://via.placeholder.com/200x100/{color}/FFFFFF?text={brand.name}'
                    response = requests.get(logo_url)
                    if response.status_code == 200:
                        brand.logo.save(
                            f'{brand.slug}-logo.png',
                            ContentFile(response.content),
                            save=True
                        )
                        self.stdout.write(f'  ✓ Added logo for {brand.name}')
                except Exception as e:
                    self.stdout.write(f'  ✗ Could not add logo for {brand.name}: {e}')

        # Update products with images
        self.stdout.write('\nAdding product images...')
        products = Product.objects.all()

        for product in products:
            if not product.image:
                try:
                    # Determine image type based on category
                    category_name = product.category.name.lower()
                    if 'travel' in category_name or 'suitcase' in category_name:
                        image_list = bag_images['travel']
                    elif 'school' in category_name or 'backpack' in category_name:
                        image_list = bag_images['backpack']
                    elif 'laptop' in category_name:
                        image_list = bag_images['laptop']
                    elif 'fashion' in category_name or 'tote' in category_name:
                        image_list = bag_images['fashion']
                    elif 'briefcase' in category_name or 'executive' in category_name:
                        image_list = bag_images['briefcase']
                    elif 'wallet' in category_name:
                        image_list = bag_images['wallet']
                    else:
                        image_list = bag_images['fashion']

                    # Pick a random image from the category
                    image_url = random.choice(image_list)

                    # Add random parameters to make each image unique
                    random_param = random.randint(1, 1000)
                    image_url = image_url.replace('&fit=crop', f'&fit=crop&random={random_param}')

                    response = requests.get(image_url)
                    if response.status_code == 200:
                        product.image.save(
                            f'{product.slug}.jpg',
                            ContentFile(response.content),
                            save=True
                        )
                        self.stdout.write(f'  ✓ Added image for {product.name}')
                except Exception as e:
                    self.stdout.write(f'  ✗ Could not add image for {product.name}: {e}')

        self.stdout.write(self.style.SUCCESS('\n✅ Demo images added successfully!'))
        self.stdout.write('\nNote: These are placeholder images from Unsplash.')
        self.stdout.write('For production, replace with actual product photos.')

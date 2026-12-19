from datetime import date
from decimal import Decimal
from django.core.management.base import BaseCommand
from apps.menus.models import MenuItem, SeasonalMenu

DEMO_ITEMS = [
    {
        'slug': 'thamel',
        'name': 'Saffron Burrata',
        'price': Decimal('850.00'),
        'location': 'Thamel',
        'description': 'Creamy burrata, saffron honey, pistachio crumble, and micro herbs.',
        'full_description': (
            'Nestled in the vibrant heart of Thamel, this dish brings together the finest '
            'Italian burrata with Nepali saffron harvested from the hills. Each plate is a '
            'canvas of flavors — the creamy richness of fresh burrata, drizzled with golden '
            'saffron honey, topped with hand-crushed pistachio crumble and delicate micro '
            'herbs sourced from local urban gardens.'
        ),
        'chef': 'Chef Anil Sharma',
        'prep_time': '25 mins',
        'serving_size': '1 person',
        'ingredients': 'Fresh Burrata, Saffron, Honey, Pistachio, Micro Herbs, Olive Oil',
        'rating': Decimal('4.8'),
        'reviews': 124,
    },
    {
        'slug': 'jhamsikhel',
        'name': 'Seared Scallops',
        'price': Decimal('1200.00'),
        'location': 'Jhamsikhel',
        'description': 'Saffron carrot purée, yuzu beurre blanc, and crispy lotus root.',
        'full_description': (
            'From the upscale dining scene of Jhamsikhel, our Seared Scallops are a '
            'celebration of ocean meets valley. Perfectly caramelized scallops rest on a '
            'bed of vibrant saffron carrot purée, kissed with Japanese yuzu beurre blanc, '
            'and crowned with paper-thin crispy lotus root chips for an unforgettable '
            'textural experience.'
        ),
        'chef': 'Chef Priya Thapa',
        'prep_time': '30 mins',
        'serving_size': '1 person',
        'ingredients': 'Fresh Scallops, Saffron, Carrots, Yuzu, Butter, Lotus Root',
        'rating': Decimal('4.9'),
        'reviews': 98,
    },
    {
        'slug': 'durbar-marg',
        'name': 'Lamb Ragout',
        'price': Decimal('950.00'),
        'location': 'Durbar Marg',
        'description': 'Slow-braised lamb, black garlic, saffron jus, and herb oil.',
        'full_description': (
            'Inspired by the regal elegance of Durbar Marg, our Lamb Ragout is a tribute '
            'to slow-cooking mastery. Tender lamb shoulder, braised for 8 hours in aromatic '
            'spices, served with fermented black garlic, a shimmering saffron jus, and '
            "finished with house-made herb oil. This dish embodies the rich culinary "
            "heritage of Nepal's royal cuisine."
        ),
        'chef': 'Chef Bikram Rana',
        'prep_time': '45 mins',
        'serving_size': '2 persons',
        'ingredients': 'Lamb Shoulder, Black Garlic, Saffron, Fresh Herbs, Red Wine, Root Vegetables',
        'rating': Decimal('4.7'),
        'reviews': 156,
    },
    {
        'slug': 'patan-dhoka',
        'name': 'Rose & Fig Delice',
        'price': Decimal('750.00'),
        'location': 'Patan Dhoka',
        'description': 'Rose panna cotta, fig compote, pistachio crunch, and saffron tuile.',
        'full_description': (
            'Drawing inspiration from the ancient artistry of Patan Dhoka, this dessert is '
            'a masterpiece of flavors and textures. Silky rose-infused panna cotta, topped '
            'with sweet fig compote made from locally grown figs, a satisfying pistachio '
            'crunch, and a delicate saffron tuile that shatters beautifully with each bite.'
        ),
        'chef': 'Chef Sunita Maharjan',
        'prep_time': '20 mins',
        'serving_size': '1 person',
        'ingredients': 'Cream, Rose Extract, Figs, Pistachio, Saffron, Sugar',
        'rating': Decimal('4.6'),
        'reviews': 89,
    },
    {
        'slug': 'lazimpat',
        'name': "Chef's Tasting Platter",
        'price': Decimal('1500.00'),
        'location': 'Lazimpat',
        'description': 'A curated five-course journey through the finest seasonal ingredients.',
        'full_description': (
            "Experience the culinary sophistication of Lazimpat with our exclusive Chef's "
            'Tasting Platter. This five-course gastronomic journey showcases the best of '
            'seasonal produce, artfully presented by our head chef. From amuse-bouche to '
            "dessert, each course tells a story of Nepal's diverse terroir and the chef's "
            'creative vision.'
        ),
        'chef': 'Chef Rajesh Hamal',
        'prep_time': '60 mins',
        'serving_size': '1 person',
        'ingredients': 'Seasonal Vegetables, Premium Proteins, Artisan Cheese, Truffles, Edible Flowers, House Spice Blend',
        'rating': Decimal('4.9'),
        'reviews': 203,
    },
    {
        'slug': 'boudha',
        'name': 'Seasonal Harvest Bowl',
        'price': Decimal('680.00'),
        'location': 'Boudha',
        'description': 'Farm-fresh seasonal vegetables, ancient grains, and herb-infused broth.',
        'full_description': (
            'Inspired by the spiritual serenity of Boudhanath, our Seasonal Harvest Bowl '
            'is a mindful dining experience. Farm-fresh vegetables from the valley\'s '
            'organic farms, ancient Himalayan grains like amaranth and buckwheat, gently '
            'simmered in an herb-infused broth that warms both body and soul. A dish that '
            'celebrates simplicity and purity.'
        ),
        'chef': 'Chef Dawa Sherpa',
        'prep_time': '35 mins',
        'serving_size': '1 person',
        'ingredients': 'Seasonal Vegetables, Amaranth, Buckwheat, Fresh Herbs, Vegetable Broth, Himalayan Salt',
        'rating': Decimal('4.5'),
        'reviews': 67,
    },
    {
        'slug': 'baneshwor',
        'name': 'Heritage Dining Experience',
        'price': Decimal('1800.00'),
        'location': 'Baneshwor',
        'description': 'Private dining with locally sourced ingredients and traditional techniques.',
        'full_description': (
            "In the bustling heart of Baneshwor, discover an exclusive Heritage Dining "
            "Experience that transports you through Nepal's culinary history. An intimate "
            'multi-course meal featuring locally sourced ingredients prepared using '
            'traditional Newari cooking techniques, paired with contemporary presentation. '
            'Each dish is a bridge between ancient flavors and modern gastronomy.'
        ),
        'chef': 'Chef Binod Baral',
        'prep_time': '90 mins',
        'serving_size': '2-4 persons',
        'ingredients': 'Local Heritage Grains, Free-Range Poultry, Himalayan Herbs, Artisan Spices, Seasonal Fruits, Aged Chhurpi',
        'rating': Decimal('4.8'),
        'reviews': 142,
    },
    {
        'slug': 'baluwatar',
        'name': 'Signature Artisan Dish',
        'price': Decimal('1100.00'),
        'location': 'Baluwatar',
        'description': "Our chef's signature creation, plated with artistic precision and seasonal flair.",
        'full_description': (
            'From the elegant neighborhood of Baluwatar, our Signature Artisan Dish '
            'represents the pinnacle of culinary craftsmanship. Each element on the plate '
            'is meticulously placed — a harmony of textures, temperatures, and flavors '
            'that evolve with every bite. Seasonal ingredients are transformed through '
            'modern techniques into a dish that is as beautiful to behold as it is '
            'extraordinary to taste.'
        ),
        'chef': 'Chef Manish Gurung',
        'prep_time': '40 mins',
        'serving_size': '1 person',
        'ingredients': 'Premium Seasonal Protein, Microgreens, Truffle Oil, Artisan Sauce, Edible Flowers, Gold Leaf',
        'rating': Decimal('4.7'),
        'reviews': 178,
    },
]


class Command(BaseCommand):
    help = 'Seed demo menu items so /api/v1/menus/items/<slug>/ resolves from the database.'

    def handle(self, *args, **options):
        menu, _ = SeasonalMenu.objects.get_or_create(
            name='Signature Collection',
            defaults={
                'description': 'Curated signature dishes across Kathmandu Valley.',
                'start_date': date.today(),
                'end_date': date(2099, 12, 31),
                'is_active': True,
            },
        )

        created_count = 0
        updated_count = 0
        for item_data in DEMO_ITEMS:
            slug = item_data['slug']
            defaults = {**item_data, 'menu': menu, 'is_active': True}
            defaults.pop('slug')
            _, created = MenuItem.objects.update_or_create(slug=slug, defaults=defaults)
            if created:
                created_count += 1
            else:
                updated_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'Demo menu seeding complete: {created_count} created, {updated_count} updated.'
            )
        )


# Valid Styles: Minimalist, Chic, Edgy, Romantic
# Valid Occasions: Work, Casual, Party, Vacation, Formal

class MakeupCatalog:
    @staticmethod
    def get_look(occasion, style):
        key = (occasion.lower(), style.lower())
        return CATALOG.get(key, CATALOG[('work', 'minimalist')]) # Default

# Colors (BGR)
PINK = (140, 140, 230)
SOFT_PINK = (180, 180, 240)
HOT_PINK = (180, 105, 255)
RED = (50, 50, 220)
DARK_RED = (20, 20, 139)
NUDE = (120, 140, 190)
PEACH = (120, 160, 220)
BROWN = (40, 70, 110)
GOLD = (50, 215, 255)
SMOKEY = (40, 40, 50)
BERRY = (80, 20, 120)
CORAL = (80, 120, 240)
MAUVE = (120, 100, 180)
BRONZE = (30, 100, 160)
BLACK = (0, 0, 0)
NAVY = (80, 50, 50)

CATALOG = {
    # --- WORK ---
    ('work', 'minimalist'): {
        'name': 'Fresh Face',
        'description': 'Clean, undetectable makeup for a professional look.',
        'base': 0.3, # Low coverage/smoothing
        'lip_color': (160, 170, 230), # Sheer Pink
        'lip_opacity': 0.3,
        'blush_color': PEACH,
        'blush_opacity': 0.15,
        'eye_color': None, # No eyeshadow
        'liner_color': None
    },
    ('work', 'chic'): {
        'name': 'Executive Polish',
        'description': 'A pulled-together look with defined features.',
        'base': 0.5,
        'lip_color': MAUVE,
        'lip_opacity': 0.5,
        'blush_color': (100, 120, 200),
        'blush_opacity': 0.2,
        'eye_color': BROWN,
        'eye_opacity': 0.15,
        'liner_color': (40, 40, 40), # Dark Grey
        'liner_opacity': 0.4
    },
    ('work', 'edgy'): {
        'name': 'Modern Professional',
        'description': 'Sharp lines and a bold lip appropriate for work.',
        'base': 0.6,
        'lip_color': BERRY,
        'lip_opacity': 0.6,
        'blush_color': NUDE,
        'blush_opacity': 0.1,
        'eye_color': (90, 90, 90),
        'eye_opacity': 0.1,
        'liner_color': BLACK,
        'liner_opacity': 0.6
    },
    ('work', 'romantic'): {
        'name': 'Soft Office',
        'description': 'Gentle hues for a welcoming vibe.',
        'base': 0.4,
        'lip_color': SOFT_PINK,
        'lip_opacity': 0.4,
        'blush_color': PINK,
        'blush_opacity': 0.2,
        'eye_color': (180, 190, 230), # Soft Lilac/Pinkish
        'eye_opacity': 0.1,
        'liner_color': BROWN,
        'liner_opacity': 0.3
    },

    # --- CASUAL ---
    ('casual', 'minimalist'): {
        'name': 'No-Makeup Makeup',
        'description': 'Enhancing natural features subtly.',
        'base': 0.2,
        'lip_color': (150, 160, 220),
        'lip_opacity': 0.2,
        'blush_color': (130, 150, 240),
        'blush_opacity': 0.15,
        'eye_color': None,
        'liner_color': None
    },
    ('casual', 'chic'): {
        'name': 'Errand Chic',
        'description': 'Effortlessly cool.',
        'base': 0.4,
        'lip_color': NUDE,
        'lip_opacity': 0.4,
        'blush_color': BRONZE,
        'blush_opacity': 0.2,
        'eye_color': BROWN,
        'eye_opacity': 0.1,
        'liner_color': None
    },
    ('casual', 'edgy'): {
        'name': 'Street Style',
        'description': 'Cool tones and a bitten lip.',
        'base': 0.4,
        'lip_color': (50, 50, 150), # Dark stain
        'lip_opacity': 0.4,
        'blush_color': None,
        'eye_color': SMOKEY,
        'eye_opacity': 0.2,
        'liner_color': BLACK,
        'liner_opacity': 0.5
    },
    ('casual', 'romantic'): {
        'name': 'Rosy Day',
        'description': 'Flushed cheeks and soft lips.',
        'base': 0.3,
        'lip_color': PINK,
        'lip_opacity': 0.35,
        'blush_color': HOT_PINK,
        'blush_opacity': 0.25,
        'eye_color': None,
        'liner_color': None
    },

    # --- PARTY ---
    ('party', 'minimalist'): {
        'name': 'Glowy Night',
        'description': 'Skin-focused with a glossy lip.',
        'base': 0.6,
        'lip_color': (100, 100, 240), # Glossy pink
        'lip_opacity': 0.4,
        'blush_color': PEACH,
        'blush_opacity': 0.3,
        'eye_color': GOLD,
        'eye_opacity': 0.2,
        'liner_color': None
    },
    ('party', 'chic'): {
        'name': 'Classic Glam',
        'description': 'Red lip and defined eyes.',
        'base': 0.8,
        'lip_color': RED,
        'lip_opacity': 0.8,
        'blush_color': NUDE,
        'blush_opacity': 0.2,
        'eye_color': GOLD,
        'eye_opacity': 0.3,
        'liner_color': BLACK,
        'liner_opacity': 0.8
    },
    ('party', 'edgy'): {
        'name': 'Smokey & Bold',
        'description': 'Intense eyes and nude lips.',
        'base': 0.8,
        'lip_color': NUDE,
        'lip_opacity': 0.6,
        'blush_color': BRONZE,
        'blush_opacity': 0.3,
        'eye_color': BLACK, # Smokey
        'eye_opacity': 0.5,
        'liner_color': BLACK,
        'liner_opacity': 0.9
    },
    ('party', 'romantic'): {
        'name': 'Date Night',
        'description': 'Seductive but soft.',
        'base': 0.7,
        'lip_color': BERRY,
        'lip_opacity': 0.6,
        'blush_color': (80, 80, 200),
        'blush_opacity': 0.3,
        'eye_color': (140, 100, 170), # Purple/Plum
        'eye_opacity': 0.3,
        'liner_color': BLACK,
        'liner_opacity': 0.6
    },

    # --- VACATION ---
    ('vacation', 'minimalist'): {
        'name': 'Beach Natural',
        'description': 'Sun-protected natural look.',
        'base': 0.2,
        'lip_color': PEACH,
        'lip_opacity': 0.3,
        'blush_color': BRONZE,
        'blush_opacity': 0.2,
        'eye_color': None,
        'liner_color': None
    },
    ('vacation', 'chic'): {
        'name': 'Resort Wear',
        'description': 'Bright lip for dinner by the sea.',
        'base': 0.5,
        'lip_color': CORAL,
        'lip_opacity': 0.6,
        'blush_color': PEACH,
        'blush_opacity': 0.25,
        'eye_color': GOLD,
        'eye_opacity': 0.2,
        'liner_color': BROWN,
        'liner_opacity': 0.4
    },
    ('vacation', 'edgy'): {
        'name': 'Sunset Liner',
        'description': 'Graphic liner and bare skin.',
        'base': 0.3,
        'lip_color': NUDE,
        'lip_opacity': 0.3,
        'blush_color': BRONZE,
        'blush_opacity': 0.2,
        'eye_color': None,
        'liner_color': (200, 100, 50), # Blue/Teal? No, BGR.. (50, 100, 200) is Orange. Let's do Blue: (255, 100, 0)
        'liner_opacity': 0.8
    },
    ('vacation', 'romantic'): {
        'name': 'Island Bloom',
        'description': 'Pink cheeks and lips.',
        'base': 0.4,
        'lip_color': HOT_PINK,
        'lip_opacity': 0.5,
        'blush_color': HOT_PINK,
        'blush_opacity': 0.3,
        'eye_color': (200, 200, 250),
        'eye_opacity': 0.15,
        'liner_color': None
    },

    # --- FORMAL ---
    ('formal', 'minimalist'): {
        'name': 'Ethereal',
        'description': 'Perfect skin and light touch.',
        'base': 0.7,
        'lip_color': (180, 190, 230),
        'lip_opacity': 0.4,
        'blush_color': PINK,
        'blush_opacity': 0.2,
        'eye_color': (200, 215, 230), # Champagne
        'eye_opacity': 0.2,
        'liner_color': BROWN,
        'liner_opacity': 0.3
    },
    ('formal', 'chic'): {
        'name': 'Red Carpet',
        'description': 'Timeless beauty.',
        'base': 0.9,
        'lip_color': DARK_RED,
        'lip_opacity': 0.8,
        'blush_color': (100, 120, 200),
        'blush_opacity': 0.2,
        'eye_color': (180, 180, 200), # Silver/Grey
        'eye_opacity': 0.25,
        'liner_color': BLACK,
        'liner_opacity': 0.7
    },
    ('formal', 'edgy'): {
        'name': 'Runway',
        'description': 'Bold structural makeup.',
        'base': 0.8,
        'lip_color': (40, 40, 100), # Dark Plum
        'lip_opacity': 0.7,
        'blush_color': (103, 73, 94), # Contour shade
        'blush_opacity': 0.4,
        'eye_color': BLACK,
        'eye_opacity': 0.3,
        'liner_color': BLACK,
        'liner_opacity': 1.0
    },
    ('formal', 'romantic'): {
        'name': 'Bridal Glow',
        'description': 'Radiant and loving.',
        'base': 0.7,
        'lip_color': SOFT_PINK,
        'lip_opacity': 0.5,
        'blush_color': PEACH,
        'blush_opacity': 0.3,
        'eye_color': GOLD,
        'eye_opacity': 0.25,
        'liner_color': BROWN,
        'liner_opacity': 0.5
    }
}

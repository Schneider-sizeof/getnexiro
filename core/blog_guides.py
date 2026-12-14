"""
getNexiro practical guides: 20 on-topic, search-driven articles
(EN / FR / AR) covering pricing, e-commerce, AI search, compliance,
performance, security and product strategy.

Each entry carries a fixed ``published`` date (YYYY-MM-DD) so
datePublished stays stable across deploys, and a branded banner is
committed under ``static/images/blog/<slug>.jpg``.
"""
from core.blog_guides_1 import GUIDES_PART_1
from core.blog_guides_2 import GUIDES_PART_2
from core.blog_guides_3 import GUIDES_PART_3
from core.blog_guides_4 import GUIDES_PART_4

ALL_GUIDE_POSTS = GUIDES_PART_1 + GUIDES_PART_2 + GUIDES_PART_3 + GUIDES_PART_4

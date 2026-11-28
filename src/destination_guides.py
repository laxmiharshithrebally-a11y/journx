"""
JOURNX — Destination Intelligence & Travel Guide Engine
Provides Safar-grade trip itineraries, daily timelines, on-ground cost breakdowns,
must-eat street food guides, and budget-based discovery.
"""

DESTINATIONS = {
    "varanasi": {
        "city": "Varanasi",
        "state": "Uttar Pradesh",
        "tagline": "The Spiritual Capital of India & Ancient Ghats on the Sacred Ganges",
        "hero_image": "https://images.unsplash.com/photo-1561361513-2d000a50f0dc?auto=format&fit=crop&w=1200&q=80",
        "best_time": {
            "recommended": "October to March (Pleasant 16°C–26°C, cool evening breezes, ideal for ghat walking)",
            "avoid": "May to June (Extreme summer heat up to 45°C) & July to August (Monsoon flood river currents)",
            "season_badge": "Winter Peak Season",
            "weather_tip": "Carry light woolens for early morning boat rides in December–January."
        },
        "on_ground_costs_per_person": {
            "stay_budget": 1500,        # 3 nights budget double sharing
            "food_dining": 1600,        # ~₹400/day
            "local_transport": 600,     # E-rickshaws, shared autos
            "sightseeing_activities": 840, # Morning boat + Sarnath ticket + temple entry
            "total_on_ground": 4540
        },
        "style_budgets_daily": {
            "backpacker": {"daily": 1160, "stay": "Hostel Dorm (Zostel / Moustache Varanasi)", "label": "Backpacker"},
            "budget": {"daily": 1350, "stay": "Budget Heritage Hotel (Double Sharing)", "label": "Budget Traveler"},
            "comfort": {"daily": 2330, "stay": "3-Star Boutique Haveli (Near Assi Ghat)", "label": "Comfort Family"},
            "luxury": {"daily": 4720, "stay": "Luxury Riverside Palace (BrijRama / Taj Ganges)", "label": "Luxury Palace"}
        },
        "must_eat_foods": [
            {
                "name": "Kachori Sabzi & Hot Jalebis",
                "place": "Ram Bhandar (Thatheri Bazaar) or Madhur Milan",
                "price": "₹60",
                "icon": "🍲",
                "timing": "Mornings 7:00 AM – 11:00 AM",
                "desc": "Crisp urad dal kachoris served with spiced hing potato curry and piping hot jalebi."
            },
            {
                "name": "Tamatar Chaat & Palak Chaat",
                "place": "Deena Chaat Bhandar (Gol Ganj) / Kashi Chat",
                "price": "₹50",
                "icon": "🥘",
                "timing": "Evenings 4:30 PM – 10:00 PM",
                "desc": "Signature Banarasi street food: slow-simmered spiced tomatoes with cashews, hing, and lemon."
            },
            {
                "name": "Winter Malaiyyo / Makhan Malai",
                "place": "Chaukhamba Gali & Godowlia Chowk",
                "price": "₹50",
                "icon": "🍨",
                "timing": "Winter Mornings (Nov – Feb)",
                "desc": "Super-light, frothy saffron-cardamom milk foam prepared under natural overnight dew."
            },
            {
                "name": "Authentic Banarasi Maghai Paan",
                "place": "Keshav Tambool Bhandar (Near BHU Lanka Gate)",
                "price": "₹30",
                "icon": "🍃",
                "timing": "Post-Lunch / Post-Dinner",
                "desc": "Tender Maghai betel leaf stuffed with organic gulkand, fragrant kattha, and silver vark."
            },
            {
                "name": "Thick Fruit Rabri Lassi",
                "place": "Blue Lassi Shop (Manikarnika Gali) or Siwon Lassi",
                "price": "₹80",
                "icon": "🥤",
                "timing": "All Day Refreshment",
                "desc": "Hand-churned earthen cup (kulhad) lassi topped with thick malai rabri and fresh pomegranate."
            }
        ],
        "places": [
            {
                "id": "v1",
                "day": 1,
                "name": "Dashashwamedh Ghat (Ganga Aarti)",
                "timing": "6:00 PM – 7:45 PM",
                "lat": 25.3069,
                "lng": 83.0104,
                "cost": "Free (Arrive 45 mins early for steps seat)",
                "icon": "🪔",
                "desc": "The most spectacular spiritual ceremony in India. Seven priests perform synchronized multi-tiered brass lamp aarti with conch shells and incense as bells ring across the river.",
                "tip": "Rent a shared wooden boat (₹150/person) on the Ganges to witness the aarti from the river perspective."
            },
            {
                "id": "v2",
                "day": 2,
                "name": "Sunrise Boat Ride (Assi to Manikarnika)",
                "timing": "5:45 AM – 8:15 AM",
                "lat": 25.2974,
                "lng": 83.0069,
                "cost": "₹300 – ₹500 (Hand-rowed boat)",
                "icon": "🚣",
                "desc": "Glide along all 84 ancient ghats in the early morning golden mist. Watch sadhus meditate, pilgrims take holy dips, and ancient palatial havelis reflect in the river.",
                "tip": "Hire a hand-rowed wooden boat rather than a noisy motorboat for a serene, poetic experience."
            },
            {
                "id": "v3",
                "day": 2,
                "name": "Kashi Vishwanath Corridor & Golden Temple",
                "timing": "10:00 AM – 1:30 PM",
                "lat": 25.3109,
                "lng": 83.0107,
                "cost": "Free General Entry (Sugam Darshan ₹300)",
                "icon": "🛕",
                "desc": "One of the twelve sacred Jyotirlingas, revered for thousands of years. The recently unveiled grand corridor connects the temple directly to the river ghats with sprawling red sandstone plazas.",
                "tip": "Deposit phones, leather belts, and smartwatches in the free biometric lockers outside Gate 4."
            },
            {
                "id": "v4",
                "day": 3,
                "name": "Sarnath Buddhist Sacred Sanctuary & Dhamek Stupa",
                "timing": "9:30 AM – 2:00 PM",
                "lat": 25.3811,
                "lng": 83.0214,
                "cost": "₹25 (ASI entry) + ₹60 auto transfer",
                "icon": "🏛️",
                "desc": "Located 10 km from Varanasi, this is the historic Deer Park where Lord Buddha delivered his first sermon after enlightenment. See the massive 5th-century Dhamek Stupa and Ashoka Lion Capital.",
                "tip": "Visit the archaeological museum right next to the stupa (closed on Fridays)."
            },
            {
                "id": "v5",
                "day": 3,
                "name": "Ancient Banarasi Alleys & Silk Handloom Walk",
                "timing": "4:00 PM – 7:30 PM",
                "lat": 25.3125,
                "lng": 83.0080,
                "cost": "Free walking exploration",
                "icon": "🛍️",
                "desc": "Weave through the medieval alleyways of Godowlia, Chowk, and Thatheri Bazaar. Watch traditional master weavers create authentic Banarasi silk brocades on centuries-old wooden pit looms.",
                "tip": "Buy directly from UP State Handloom Emporiums or verified weaver cooperatives to avoid middlemen."
            },
            {
                "id": "v6",
                "day": 4,
                "name": "Assi Ghat (Subah-e-Banaras Cultural Dawn)",
                "timing": "5:30 AM – 7:45 AM",
                "lat": 25.2885,
                "lng": 83.0035,
                "cost": "Free public attendance",
                "icon": "🧘",
                "desc": "Start your day with Vedic chanting, live classical Indian sitar/flute recitals, and public sunrise yoga on the steps of southernmost Assi Ghat.",
                "tip": "Head straight to Pizzeria Vaatika Cafe nearby for hot masala tea and freshly baked apple pie."
            }
        ],
        "daily_routine": [
            {
                "day": "Day 1",
                "title": "Arrival, Ghat Ingress & Grand Evening Ganga Aarti",
                "morning": "Arrival at Varanasi Junction (BSB) / Lal Bahadur Shastri Airport. Shared e-rickshaw or taxi to your hotel or riverside heritage stay. Freshen up and decompress.",
                "afternoon": "Stroll down the lively alleys of Godowlia Chowk. Savor hot Kachori Sabzi with sweet jalebis at Ram Bhandar, followed by cold saffron lassi.",
                "evening": "Head to Dashashwamedh Ghat by 5:45 PM. Secure a step seat or board a wooden boat to watch the world-renowned multi-priest Ganga Aarti with burning brass lamps.",
                "night": "Dinner at a rooftop riverside diner overlooking the Ganges. Complete the night with authentic melt-in-mouth Banarasi Maghai Paan.",
                "stops": "Godowlia Market • Dashashwamedh Ghat • Ganga Aarti",
                "hotel": "Riverside Heritage Stay / Hotel near Assi Ghat",
                "spend_estimate": 1150
            },
            {
                "day": "Day 2",
                "title": "The Golden Dawn, Sacred Kashi Vishwanath & Manikarnika",
                "morning": "5:30 AM wake-up for a quiet sunrise rowboat journey from Assi Ghat to Manikarnika Ghat. Witness morning prayers, temple bells, and sunrise reflections.",
                "afternoon": "Visit the majestic Kashi Vishwanath Golden Temple Corridor. Walk through the sprawling pavilions and touch the sacred waters at Manikarnika Ghat.",
                "evening": "Explore the famous street food scene of Varanasi: head to Deena Chaat Bhandar for sizzling Tamatar Chaat and crunchy Palak Chaat.",
                "night": "Quiet evening walk along the peaceful illuminated ghats from Scindia Ghat to Panchganga Ghat.",
                "stops": "Assi Ghat Sunrise • Kashi Vishwanath • Deena Chaat",
                "hotel": "Riverside Heritage Stay / Hotel near Assi Ghat",
                "spend_estimate": 1350
            },
            {
                "day": "Day 3",
                "title": "Sarnath Excursion, Ashoka Pillars & Silk Weavers",
                "morning": "Post breakfast, take an auto-rickshaw (30 mins) to Sarnath. Walk around the serene Dhamek Stupa, Mulagandha Kuti Vihar, and Tibetan Buddhist monasteries.",
                "afternoon": "Tour the Sarnath Archaeological Museum to view the original 3rd-century BC Ashoka Lion Capital (National Emblem of India).",
                "evening": "Return to Varanasi city; navigate the narrow weaver colonies of Madanpura and Peelikothi to witness master Banarasi silk sarees being woven by hand.",
                "night": "Dinner at Baati Chokha restaurant for authentic UP rural thali: fire-roasted litti-chokha with pure desi ghee and sattu drink.",
                "stops": "Sarnath Stupa • Sarnath Museum • Silk Weavers Colony",
                "hotel": "Riverside Heritage Stay / Hotel near Assi Ghat",
                "spend_estimate": 1420
            },
            {
                "day": "Day 4",
                "title": "Subah-e-Banaras, Assi Ghat Ragas & Farewell Souvenirs",
                "morning": "Experience Subah-e-Banaras at Assi Ghat: classical morning ragas, holy chanting, and riverside yoga as dawn lights up the river horizon.",
                "afternoon": "Pack bags, souvenir shopping for brass idols, handcrafted wooden toys, and authentic Banarasi sweets (Lal Peda from Rajbandhu).",
                "evening": "Check out from hotel, transfer to Varanasi Junction railway station or airport for return journey home.",
                "night": "Comfortable overnight transit with unforgettable spiritual memories of Kashi.",
                "stops": "Assi Ghat Ragas • Souvenir Emporiums • Station Departure",
                "hotel": "Homebound Transit",
                "spend_estimate": 850
            }
        ]
    },

    "goa": {
        "city": "Goa",
        "state": "Goa",
        "tagline": "Sun-Kissed Golden Coast, Portuguese Architecture & Tropical Shacks",
        "hero_image": "https://images.unsplash.com/photo-1512343879784-a960bf40e7f2?auto=format&fit=crop&w=1200&q=80",
        "best_time": {
            "recommended": "November to February (Pleasant 22°C–31°C, warm sunshine, calm sea waters)",
            "avoid": "April to May (Heavy humidity up to 36°C); July–August is heavy monsoon (great for waterfalls, not beaches)",
            "season_badge": "Winter Beach Peak",
            "weather_tip": "Rent a scooter or self-drive Thar for total freedom across coastal roads."
        },
        "on_ground_costs_per_person": {
            "stay_budget": 2100,        # 3 nights sharing
            "food_dining": 2200,        # Seafood & beach shacks
            "local_transport": 1050,    # Scooter rental @ ₹350/day + petrol
            "sightseeing_activities": 900,  # Fort entry, water sports, church tours
            "total_on_ground": 6250
        },
        "style_budgets_daily": {
            "backpacker": {"daily": 1450, "stay": "Beach Hostel (Hosteller / Pappi Chulo)", "label": "Backpacker"},
            "budget": {"daily": 1950, "stay": "Budget Coastal Guesthouse", "label": "Budget Traveler"},
            "comfort": {"daily": 3400, "stay": "3-Star Beach Resort with Pool", "label": "Comfort Couple/Friends"},
            "luxury": {"daily": 6800, "stay": "5-Star Luxury Beach Villa (Taj / W Goa)", "label": "Luxury Resort"}
        },
        "must_eat_foods": [
            {
                "name": "Goan Fish Thali & Kingfish Fry",
                "place": "Ritz Classic (Panaji) or Vinayak Family Restaurant (Assagao)",
                "price": "₹260",
                "icon": "🐟",
                "timing": "Lunch 12:30 PM – 3:30 PM",
                "desc": "Crispy rava-fried kingfish, kismoor prawn salad, crab curry, rice, sol kadi, and fresh clams."
            },
            {
                "name": "Pork Vindaloo & Poee Bread",
                "place": "Florentine Bar (Saligao) or Martin's Corner (Betalbatim)",
                "price": "₹320",
                "icon": "🍖",
                "timing": "Dinner",
                "desc": "Traditional Goan Catholic pork curry marinated in feni vinegar, garlic, and fiery red Kashmiri chillies."
            },
            {
                "name": "Bebinca & Dodol Coconut Sweets",
                "place": "Simonia Bakery (Mapusa) or Confeitaria 31 de Janeiro (Fontainhas)",
                "price": "₹120",
                "icon": "🍰",
                "timing": "Afternoon Tea",
                "desc": "Famous multi-layered Goan dessert made with coconut milk, egg yolks, sugar, and pure ghee."
            },
            {
                "name": "Cafreal Chicken with Poi",
                "place": "Florentine Bar & Restaurant (Saligao)",
                "price": "₹280",
                "icon": "🍗",
                "timing": "Lunch / Dinner",
                "desc": "Tender chicken roasted in a vibrant, herbaceous green paste of fresh coriander, cloves, and lime juice."
            }
        ],
        "places": [
            {
                "id": "g1",
                "day": 1,
                "name": "Anjuna Beach & Curlies Sunset Point",
                "timing": "4:30 PM – 7:30 PM",
                "lat": 15.5807,
                "lng": 73.7431,
                "cost": "Free entry (Food extra)",
                "icon": "🏖️",
                "desc": "Iconic rocky coastline with bohemian beach shacks, flea market vibes, and dramatic Arabian Sea sunsets.",
                "tip": "Arrive by 5:00 PM to grab front-row deck chairs before the sunset rush."
            },
            {
                "id": "g2",
                "day": 2,
                "name": "Chapora Fort & Vagator Bay",
                "timing": "9:00 AM – 11:30 AM",
                "lat": 15.6059,
                "lng": 73.7389,
                "cost": "Free entry",
                "icon": "🏰",
                "desc": "Historic 17th-century red laterite bastion overlooking the Chapora River estuary and Vagator beaches.",
                "tip": "Wear grippy sneakers for the 10-minute red stone uphill climb."
            },
            {
                "id": "g3",
                "day": 2,
                "name": "Fort Aguada & Sea Lighthouse",
                "timing": "3:30 PM – 6:00 PM",
                "lat": 15.4925,
                "lng": 73.7736,
                "cost": "₹25 (ASI entry)",
                "icon": "⚓",
                "desc": "Commanding Portuguese fortress built in 1612 to protect against Dutch fleets, featuring a four-story freshwater reservoir and lighthouse.",
                "tip": "Visit the Lower Fort near Sinquerim beach for panoramic seaside views."
            },
            {
                "id": "g4",
                "day": 3,
                "name": "Fontainhas Latin Quarter (Panaji Heritage Walk)",
                "timing": "9:30 AM – 1:00 PM",
                "lat": 15.4989,
                "lng": 73.8315,
                "cost": "Free walking tour",
                "icon": "🏘️",
                "desc": "Asia's only authentic Latin Quarter. Stroll pastel-colored yellow, blue, and terracotta Portuguese colonial villas with tiled roofs and wrought-iron balconies.",
                "tip": "Grab freshly baked pastéis de nata (egg tarts) at Confeitaria 31 de Janeiro."
            },
            {
                "id": "g5",
                "day": 3,
                "name": "Basilica of Bom Jesus & Old Goa Churches",
                "timing": "2:30 PM – 5:00 PM",
                "lat": 15.5009,
                "lng": 73.9116,
                "cost": "Free entry",
                "icon": "⛪",
                "desc": "UNESCO World Heritage site containing the sacred mortal remains of St. Francis Xavier, renowned for baroque Manueline architecture.",
                "tip": "Modest clothing required (shoulders and knees covered)."
            },
            {
                "id": "g6",
                "day": 4,
                "name": "Palolem Crescent Beach & Butterfly Island",
                "timing": "9:00 AM – 2:00 PM",
                "lat": 15.0100,
                "lng": 74.0232,
                "cost": "₹400/person (Boat to Butterfly beach)",
                "icon": "🐬",
                "desc": "Idyllic crescent bay in South Goa with calm turquoise waters, colorful beach huts, and dolphin spotting cruises.",
                "tip": "Kayaking here is calm and beginner-friendly during morning hours."
            }
        ],
        "daily_routine": [
            {
                "day": "Day 1",
                "title": "Coastal Ingress, Scooter Pick-up & Anjuna Sunset",
                "morning": "Arrival at MOPA / Dabolim airport or Madgaon station. Transfer to North Goa; rent a scooter (₹350/day) and check into your beach stay.",
                "afternoon": "Unwind with chilled kokum juice and Goan prawn curry at a local beach shack in Candolim or Calangute.",
                "evening": "Ride along the coastal palm roads to Anjuna Beach. Grab a sea-facing beanbag to watch the crimson Arabian Sea sunset.",
                "night": "Dinner at a live acoustic beach cafe with fresh garlic butter calamari and chilled beverages.",
                "stops": "Candolim Beach • Anjuna Sunset Point • Beach Shack Dinner",
                "hotel": "North Goa Boutique Guesthouse / Resort",
                "spend_estimate": 1450
            },
            {
                "day": "Day 2",
                "title": "Fortresses of the Sea: Chapora, Vagator & Aguada",
                "morning": "Morning ride to Chapora Fort; enjoy the panoramic view of Vagator cliff and Arabian waves.",
                "afternoon": "Authentic seafood lunch at Vinayak Family Restaurant in Assagao (try their famous fried mackerel & prawn thali).",
                "evening": "Visit Fort Aguada and its historic lighthouse. Watch the sea spray against the centuries-old laterite ramparts.",
                "night": "Dinner in vibrant Baga or Assagao at an open-air garden bistro with wood-fired sourdough pizza.",
                "stops": "Chapora Fort • Vinayak Family Lunch • Fort Aguada",
                "hotel": "North Goa Boutique Guesthouse / Resort",
                "spend_estimate": 1650
            },
            {
                "day": "Day 3",
                "title": "Portuguese Heritage: Fontainhas Walk & Old Goa Cathedrals",
                "morning": "Drive to Panaji's Latin Quarter (Fontainhas). Explore vibrant cobblestone alleys, Portuguese azulejo tiles, and boutique art galleries.",
                "afternoon": "Goan lunch at Ritz Classic in Panaji. Continue to Old Goa to visit the majestic Basilica of Bom Jesus and Se Cathedral.",
                "evening": "Mandovi River sunset cruise or leisurely walk along Miramar Beach promenade.",
                "night": "Fine dining at a heritage Portuguese villa restaurant in Panaji serving chicken cafreal and bebinca.",
                "stops": "Fontainhas • Ritz Classic • Basilica of Bom Jesus",
                "hotel": "North Goa Boutique Guesthouse / Resort",
                "spend_estimate": 1550
            },
            {
                "day": "Day 4",
                "title": "South Goa Tranquility: Palolem Beach & Return Departure",
                "morning": "Scenic morning drive to South Goa's paradise: Palolem Beach. Enjoy swimming in calm turquoise waters and dolphin spotting.",
                "afternoon": "Beachside lunch with fresh coconut water and grilled snapper at a wooden shack on Palolem beach.",
                "evening": "Souvenir shopping for Goan cashew feni, roasted cashews, spices, and bohemian beachwear.",
                "night": "Return scooter, transfer to airport/station for departure with sun-kissed memories.",
                "stops": "Palolem Beach • Dolphin Bay • Cashew Spices Shopping",
                "hotel": "Departure Transit",
                "spend_estimate": 1100
            }
        ]
    },

    "jaipur": {
        "city": "Jaipur",
        "state": "Rajasthan",
        "tagline": "The Pink City of Royal Fortresses, Palaces & Princely Splendor",
        "hero_image": "https://images.unsplash.com/photo-1599661046289-e31897846e41?auto=format&fit=crop&w=1200&q=80",
        "best_time": {
            "recommended": "October to March (Pleasant 12°C–25°C, sunny days and cool royal evenings)",
            "avoid": "April to June (Scorching desert heat exceeding 43°C)",
            "season_badge": "Winter Royal Peak",
            "weather_tip": "Carry sunglasses and a sun hat for fort ramparts in the afternoon."
        },
        "on_ground_costs_per_person": {
            "stay_budget": 1600,
            "food_dining": 1500,
            "local_transport": 750,
            "sightseeing_activities": 950,
            "total_on_ground": 4800
        },
        "style_budgets_daily": {
            "backpacker": {"daily": 1180, "stay": "Heritage Hostel (Zostel Jaipur)", "label": "Backpacker"},
            "budget": {"daily": 1450, "stay": "Traditional Haveli Double Sharing", "label": "Budget Explorer"},
            "comfort": {"daily": 2600, "stay": "3-Star Royal Heritage Hotel", "label": "Comfort Family"},
            "luxury": {"daily": 5900, "stay": "5-Star Palace Stay (Rambagh / Samode)", "label": "Royal Luxury"}
        },
        "must_eat_foods": [
            {
                "name": "Pyaaz Kachori & Mawa Kachori",
                "place": "Rawat Mishtan Bhandar (Sindhi Camp)",
                "price": "₹55",
                "icon": "🥟",
                "timing": "Morning Breakfast",
                "desc": "Crispy golden pastry stuffed with spiced caramelized onions, served with tangy tamarind chutney."
            },
            {
                "name": "Dal Baati Churma Thali",
                "place": "Laxmi Mishtan Bhandar (LMB) or Chokhi Dhani",
                "price": "₹280",
                "icon": "🍲",
                "timing": "Lunch 1:00 PM – 3:30 PM",
                "desc": "Baked wheat baatis dipped in aromatic desi ghee, served with spicy panchmel dal and sweet churma."
            },
            {
                "name": "Creamy Earthen Kulhad Lassi",
                "place": "Lassiwala (Shop 312, MI Road, since 1944)",
                "price": "₹80",
                "icon": "🥛",
                "timing": "Morning to 2:00 PM (Sells out fast!)",
                "desc": "Thick, chilled curd lassi topped with rich clotted cream in an earthen clay cup."
            },
            {
                "name": "Laal Maas (Royal Mutton Curry)",
                "place": "Handi Restaurant or Spice Court",
                "price": "₹420",
                "icon": "🍖",
                "timing": "Dinner",
                "desc": "Historic warrior mutton dish slow-cooked with fiery Rajasthani Mathania red chillies and smoked ghee."
            }
        ],
        "places": [
            {
                "id": "j1",
                "day": 1,
                "name": "Hawa Mahal (Palace of Winds)",
                "timing": "9:00 AM – 11:30 AM",
                "lat": 26.9239,
                "lng": 75.8267,
                "cost": "₹50 (ASI Entry)",
                "icon": "🏛️",
                "desc": "Iconic pink sandstone facade with 953 honeycomb latticed windows designed for royal women to observe street processions unseen.",
                "tip": "Sit at Wind View Cafe right across the street on the rooftop for the perfect photo angle."
            },
            {
                "id": "j2",
                "day": 1,
                "name": "City Palace & Jantar Mantar Observatory",
                "timing": "12:00 PM – 4:00 PM",
                "lat": 26.9258,
                "lng": 75.8236,
                "cost": "₹200 (Composite Ticket)",
                "icon": "👑",
                "desc": "Royal residence of the Maharaja of Jaipur alongside the world's largest stone astronomical sundial built by Sawai Jai Singh II.",
                "tip": "Hire a certified guide at Jantar Mantar to understand the genius stone shadow calculations."
            },
            {
                "id": "j3",
                "day": 2,
                "name": "Amer Fort & Maota Lake",
                "timing": "8:30 AM – 1:00 PM",
                "lat": 26.9855,
                "lng": 75.8513,
                "cost": "₹100 (ASI Entry)",
                "icon": "🏰",
                "desc": "Grand hilltop fortress blending Rajput and Mughal architecture, famous for the breathtaking Sheesh Mahal (Mirror Palace) that glows with a single candle.",
                "tip": "Arrive early at 8:30 AM to beat the tourist crowds and morning sun."
            },
            {
                "id": "j4",
                "day": 2,
                "name": "Nahargarh Fort (Sunset Over Pink City)",
                "timing": "4:30 PM – 7:00 PM",
                "lat": 26.9372,
                "lng": 75.8155,
                "cost": "₹50",
                "icon": "🌅",
                "desc": "Perched high on the Aravalli hills, offering the most spectacular panoramic view of the entire illuminated Jaipur city at sunset.",
                "tip": "Have tea at Padao open-air restaurant on the fort edge as city lights twinkle."
            },
            {
                "id": "j5",
                "day": 3,
                "name": "Johari Bazaar & Bapu Bazaar Shopping",
                "timing": "11:00 AM – 6:00 PM",
                "lat": 26.9211,
                "lng": 75.8258,
                "cost": "Free shopping walk",
                "icon": "💍",
                "desc": "World-famous gemstone, kundan-meenakari jewelry, bandhani block-print textiles, and leather juttis.",
                "tip": "Politely bargain starting at 30-40% below initial quoted prices."
            }
        ],
        "daily_routine": [
            {
                "day": "Day 1",
                "title": "The Pink City Heart: Hawa Mahal, City Palace & LMB Thali",
                "morning": "Breakfast with hot Pyaaz Kachori at Rawat Mishtan. Head to Hawa Mahal for morning photographs.",
                "afternoon": "Explore the royal courtyards of the City Palace and marvel at the giant sundials of Jantar Mantar.",
                "evening": "Stroll through the bustling pink arcades of Johari Bazaar; drink thick lassi at Lassiwala.",
                "night": "Authentic Rajasthani Dal Baati Churma dinner with folk music and cultural dancers.",
                "stops": "Hawa Mahal • City Palace • Johari Bazaar",
                "hotel": "Heritage Haveli Stay in Jaipur",
                "spend_estimate": 1250
            },
            {
                "day": "Day 2",
                "title": "Hilltop Fortresses: Amer Palace & Nahargarh Sunset",
                "morning": "Scenic morning drive past Jal Mahal to the grand Amer Fort. Tour the Hall of Mirrors (Sheesh Mahal).",
                "afternoon": "Lunch at 1135 AD inside Amer Fort or traditional cafe nearby. Explore stepwells of Panna Meena Ka Kund.",
                "evening": "Drive up the winding Aravalli roads to Nahargarh Fort for an unforgettable golden hour sunset.",
                "night": "Dinner at an open-air rooftop lounge in the city featuring spicy Laal Maas and garlic naan.",
                "stops": "Amer Fort • Panna Meena Kund • Nahargarh Sunset",
                "hotel": "Heritage Haveli Stay in Jaipur",
                "spend_estimate": 1450
            },
            {
                "day": "Day 3",
                "title": "Royal Crafts, Jaipuri Quilts & Departure",
                "morning": "Visit Albert Hall Museum; feed the pigeons at Ram Niwas Bagh and view the Indo-Saracenic palace.",
                "afternoon": "Shop for lightweight Jaipuri razai (quilts), blue pottery, and handcrafted leather footwear at Bapu Bazaar.",
                "evening": "Final cup of spiced chai with onion samosas, transfer to Jaipur Junction or airport for return journey.",
                "night": "Comfortable transit home with regal memories of Rajasthan.",
                "stops": "Albert Hall • Bapu Bazaar • Departure Station",
                "hotel": "Homebound Transit",
                "spend_estimate": 950
            }
        ]
    },

    "manali": {
        "city": "Manali",
        "state": "Himachal Pradesh",
        "tagline": "Himalayan Pine Valleys, Snow Peaks & Rohtang Alpine Adventures",
        "hero_image": "https://images.unsplash.com/photo-1626621341517-bbf3d9990a23?auto=format&fit=crop&w=1200&q=80",
        "best_time": {
            "recommended": "October to February (For snow, skiing & winter wonder); March to June (Pleasant 10°C–24°C summer escapes)",
            "avoid": "July to August (Heavy monsoon landslides and flash flood risks along Beas river)",
            "season_badge": "Winter Snow Peak",
            "weather_tip": "Keep heavy woolens, gloves, and waterproof snow boots handy for Solang and Atal Tunnel."
        },
        "on_ground_costs_per_person": {
            "stay_budget": 1800,
            "food_dining": 1700,
            "local_transport": 1200,
            "sightseeing_activities": 1100,
            "total_on_ground": 5800
        },
        "style_budgets_daily": {
            "backpacker": {"daily": 1350, "stay": "Hostel in Old Manali (Zostel / Alt Life)", "label": "Backpacker"},
            "budget": {"daily": 1750, "stay": "Pine Valley Guesthouse Double Sharing", "label": "Budget Traveler"},
            "comfort": {"daily": 3100, "stay": "3-Star Mountain View Cottage", "label": "Comfort Family"},
            "luxury": {"daily": 6200, "stay": "Luxury Alpine Spa Resort (Span / Solang Valley)", "label": "Luxury Resort"}
        },
        "must_eat_foods": [
            {
                "name": "Himachali Siddu with Ghee & Chutney",
                "place": "Siddu Corner (Old Manali) or Chopsticks",
                "price": "₹90",
                "icon": "🥟",
                "timing": "Snack / Lunch",
                "desc": "Steamed fermented wheat bun stuffed with crushed walnuts, poppy seeds, and spices, drenched in desi ghee."
            },
            {
                "name": "Pan-Fried Himalayan River Trout",
                "place": "Johnson's Cafe (Near Circuit House)",
                "price": "₹450",
                "icon": "🐟",
                "timing": "Dinner",
                "desc": "Fresh caught Beas river rainbow trout pan-fried in garlic herb butter with boiled potatoes and greens."
            },
            {
                "name": "Steaming Thukpa & Tibetan Momos",
                "place": "Chopsticks Restaurant or Dylan's Toasted Cafe",
                "price": "₹150",
                "icon": "🍜",
                "timing": "Chilly Evenings",
                "desc": "Hearty Tibetan noodle soup in rich aromatic broth with mountain greens and hand-rolled steamed momos."
            }
        ],
        "places": [
            {
                "id": "m1",
                "day": 1,
                "name": "Hadimba Devi Ancient Cedar Temple",
                "timing": "9:00 AM – 12:00 PM",
                "lat": 32.2483,
                "lng": 77.1818,
                "cost": "Free entry",
                "icon": "🛕",
                "desc": "Unique 16th-century four-tiered pagoda temple constructed entirely of wood and stone amidst towering giant deodar cedar forests.",
                "tip": "Take a photo with fluffy Angora rabbits and mountain yaks near the temple gardens."
            },
            {
                "id": "m2",
                "day": 1,
                "name": "Old Manali Cafe Alleys & Manu Temple",
                "timing": "2:00 PM – 7:30 PM",
                "lat": 32.2547,
                "lng": 77.1783,
                "cost": "Free walking exploration",
                "icon": "☕",
                "desc": "Bohemian cobblestone streets lined with live music cafes, apple orchards, bakeries, and hippie clothing stores.",
                "tip": "Try cinnamon apple pie and hot mountain cider at Dylan's Sweet Cafe."
            },
            {
                "id": "m3",
                "day": 2,
                "name": "Solang Valley Snow Point & Paragliding",
                "timing": "9:00 AM – 3:30 PM",
                "lat": 32.3166,
                "lng": 77.1578,
                "cost": "Free entry (Paragliding/Zorbing extra)",
                "icon": "⛷️",
                "desc": "Spectacular adventure valley surrounded by glaciated Himalayan peaks, famous for skiing, paragliding, and quad biking.",
                "tip": "Rent snow suits and gum boots from government-approved roadside stalls before the valley."
            },
            {
                "id": "m4",
                "day": 3,
                "name": "Atal Tunnel & Sissu Lahaul Valley Gateway",
                "timing": "8:30 AM – 2:30 PM",
                "lat": 32.4419,
                "lng": 77.1558,
                "cost": "Free tunnel passage",
                "icon": "🏔️",
                "desc": "World's longest highway tunnel above 10,000 feet (9.02 km). Exit into the breathtaking, arid trans-Himalayan moonscape of Sissu Waterfall in Lahaul Valley.",
                "tip": "Cross the tunnel early morning; weather changes rapidly after 3:00 PM."
            }
        ],
        "daily_routine": [
            {
                "day": "Day 1",
                "title": "Cedar Forest Ingress, Hadimba Temple & Old Manali Cafes",
                "morning": "Morning arrival in Manali via Volvo/Cab. Check into your mountain cottage. Hot ginger-lemon-honey tea with mountain views.",
                "afternoon": "Walk through ancient deodar woods to Hadimba Temple and Ghatotkach shrine.",
                "evening": "Stroll down the bohemian alleys of Old Manali; enjoy wood-fired pizza and acoustic guitar sessions at Cafe 1947.",
                "night": "Dinner with warm Tibetan Thukpa and steamed momos, relax by a warm fireplace.",
                "stops": "Hadimba Temple • Old Manali Alleys • Cafe 1947",
                "hotel": "Pine View Mountain Resort in Manali",
                "spend_estimate": 1350
            },
            {
                "day": "Day 2",
                "title": "Solang Valley Adventures, Snow Sports & Cable Car",
                "morning": "Head up to Solang Valley (14 km). Snow activities, ropeway cable car ride to Mount Phatru viewpoint.",
                "afternoon": "Warm Maggi and Himachali Siddu with pure ghee at mountain shacks overlooking snow peaks.",
                "evening": "Return via Vashisht village; dip in the natural therapeutic hot sulfur springs.",
                "night": "Pan-fried trout dinner at Johnson's Cafe near Mall Road.",
                "stops": "Solang Valley • Vashisht Hot Springs • Johnson's Cafe",
                "hotel": "Pine View Mountain Resort in Manali",
                "spend_estimate": 1750
            },
            {
                "day": "Day 3",
                "title": "Atal Tunnel Odyssey, Sissu Waterfalls & Mall Road Shopping",
                "morning": "Drive through the engineering marvel of Atal Tunnel to Sissu in Lahaul. Walk to the majestic Sissu waterfall.",
                "afternoon": "Warm lunch in Sissu overlooking Pir Panjal snow ranges before returning back through the tunnel.",
                "evening": "Evening stroll along Mall Road; shop for Kullu woolen shawls, wooden handicrafts, and fresh apple jam.",
                "night": "Overnight Volvo bus or cab departure back towards Chandigarh/Delhi.",
                "stops": "Atal Tunnel • Sissu Waterfall • Mall Road Shopping",
                "hotel": "Homebound Transit",
                "spend_estimate": 1400
            }
        ]
    }
}

def get_destination_guide(origin, destination, days=4, travelers=2, budget=50000):
    """
    Returns rich Safar-grade destination data, best time to visit,
    on-ground cost breakdown, must-eat street foods, and day-by-day routines.
    """
    dest_key = destination.lower().split('(')[0].strip()
    
    # Check if exact known guide exists
    for k in DESTINATIONS:
        if k in dest_key or dest_key in k:
            guide = dict(DESTINATIONS[k])
            # Adjust daily routine to match the requested days
            guide = _tailor_guide_to_days(guide, days, origin)
            return guide

    # Dynamic fallback generator for any custom destination
    return _generate_dynamic_guide(origin, destination, days, travelers, budget)

def _tailor_guide_to_days(guide, days, origin):
    """Adjusts routine array to exactly match the requested duration"""
    routine = list(guide.get("daily_routine", []))
    if days < len(routine):
        # Truncate and ensure last day is departure
        truncated = routine[:days]
        truncated[-1] = {
            "day": f"Day {days}",
            "title": f"Wrap-Up, Souvenir Shopping & Departure to {origin}",
            "morning": "Leisurely breakfast, final stroll around local markets, and packing.",
            "afternoon": "Souvenir shopping for local handicrafts, tea, and specialty foods.",
            "evening": f"Check out from hotel, transfer to station or airport for return journey to {origin}.",
            "night": f"Safe arrival back in {origin} with wonderful travel memories.",
            "stops": "Local Markets • Hotel Checkout • Departure Station",
            "hotel": "Homebound Transit",
            "spend_estimate": 850
        }
        guide["daily_routine"] = truncated
    elif days > len(routine):
        # Expand with extra leisure and exploration days
        for extra in range(len(routine) + 1, days + 1):
            if extra == days:
                routine.append({
                    "day": f"Day {extra}",
                    "title": f"Journey Farewell & Return to {origin}",
                    "morning": "Relaxed breakfast and packing up.",
                    "afternoon": "Final city viewpoints and last-minute shopping.",
                    "evening": f"Station/Airport transfer for travel back to {origin}.",
                    "night": "Homebound journey.",
                    "stops": "City Viewpoint • Checkout • Departure",
                    "hotel": "Homebound Transit",
                    "spend_estimate": 900
                })
            else:
                routine.append({
                    "day": f"Day {extra}",
                    "title": f"Hidden Trails & Deep Regional Exploration",
                    "morning": "Offbeat day trip to secluded viewpoints, heritage villages, or nature sanctuaries.",
                    "afternoon": "Lunch at an authentic village bistro with regional cuisine.",
                    "evening": "Sunset at a peaceful quiet vista, artisan workshops tour.",
                    "night": "Relaxed candlelit dinner at a regional restaurant.",
                    "stops": "Offbeat Village • Scenic Vista • Local Bistro",
                    "hotel": f"{guide['city']} Hotel / Resort",
                    "spend_estimate": 1200
                })
        guide["daily_routine"] = routine

    return guide

def _generate_dynamic_guide(origin, destination, days, travelers, budget):
    """Generates realistic Indian travel guide for any custom city pair"""
    city_name = destination.split('(')[0].strip()
    return {
        "city": city_name,
        "state": "India",
        "tagline": f"Scenic Exploration & Cultural Journey to {city_name}",
        "hero_image": "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?auto=format&fit=crop&w=1200&q=80",
        "best_time": {
            "recommended": "October to March (Pleasant weather, ideal for overland sightseeing)",
            "avoid": "Peak summer months (High afternoon temperatures)",
            "season_badge": "Optimal Touring Season",
            "weather_tip": "Carry comfortable walking shoes and light seasonal clothing."
        },
        "on_ground_costs_per_person": {
            "stay_budget": round(days * 450),
            "food_dining": round(days * 400),
            "local_transport": round(days * 180),
            "sightseeing_activities": round(days * 200),
            "total_on_ground": round(days * 1230)
        },
        "style_budgets_daily": {
            "backpacker": {"daily": 1150, "stay": "Hostel / Budget Dorm", "label": "Backpacker"},
            "budget": {"daily": 1400, "stay": "Standard Hotel (Sharing)", "label": "Budget Traveler"},
            "comfort": {"daily": 2500, "stay": "3-Star Boutique Hotel", "label": "Comfort Family"},
            "luxury": {"daily": 5200, "stay": "Luxury 5-Star Resort", "label": "Luxury Resort"}
        },
        "must_eat_foods": [
            {
                "name": f"{city_name} Regional Special Thali",
                "place": "Top Rated Local Heritage Mess",
                "price": "₹180",
                "icon": "🍲",
                "timing": "Lunch",
                "desc": "Authentic regional thali featuring freshly prepared seasonal vegetable curries, dal, hot rotis, and local dessert."
            },
            {
                "name": "Local Street Bites & Sweets",
                "place": "Town Center Main Bazaar",
                "price": "₹60",
                "icon": "🥟",
                "timing": "Evening Snack",
                "desc": "Crispy regional snacks, hot spiced tea in clay cups, and traditional local confectioneries."
            }
        ],
        "places": [
            {
                "id": "d1",
                "day": 1,
                "name": f"{city_name} City Center & Historic Bazaar",
                "timing": "10:00 AM – 2:00 PM",
                "lat": 17.3850,
                "lng": 78.4867,
                "cost": "Free walking exploration",
                "icon": "🏛️",
                "desc": f"The vibrant cultural heart of {city_name} with heritage architecture and traditional marketplaces.",
                "tip": "Carry cash for local street vendors and small stalls."
            },
            {
                "id": "d2",
                "day": 2,
                "name": f"{city_name} Panoramic Sunset Viewpoint",
                "timing": "4:30 PM – 7:00 PM",
                "lat": 17.4000,
                "lng": 78.5000,
                "cost": "Free",
                "icon": "🌅",
                "desc": f"Famous scenic viewpoint offering breathtaking panoramic vistas of {city_name} at dusk.",
                "tip": "Arrive 30 minutes before sunset for the best lighting."
            }
        ],
        "daily_routine": [
            {
                "day": f"Day {d}",
                "title": f"Explore {city_name} — Stage {d}",
                "morning": f"Morning breakfast and departure to prominent viewpoints and cultural attractions in {city_name}.",
                "afternoon": "Authentic lunch at a local regional restaurant; time for photography and walks.",
                "evening": "Sunset at the scenic spot, followed by street food exploration in town.",
                "night": "Dinner at a local restaurant, unwind at your hotel.",
                "stops": "Heritage Viewpoint • Central Market • Sunset Point",
                "hotel": f"{city_name} Hotel",
                "spend_estimate": 1250
            } for d in range(1, days + 1)
        ]
    }

def handle_ai_chat_query(prompt, context=None):
    """
    Handles conversational trip discovery:
    - Budget-based discovery ('trip under 15000', 'budget 20000')
    - Days-based discovery ('weekend trip', '3 days from Delhi')
    - Destination questions ('what to eat in Varanasi', 'best time for Goa')
    - Trip planning commands
    """
    p = prompt.lower().strip()
    
    # 1. Check for budget-first discovery
    budget_val = None
    for token in p.replace('₹', ' ').replace('rs', ' ').replace(',', ' ').split():
        if token.isdigit() and int(token) >= 4000:
            budget_val = int(token)
            break
            
    # Check for days
    days_val = 3
    for token in p.split():
        if token.isdigit() and 1 <= int(token) <= 15:
            days_val = int(token)
            break
        elif 'weekend' in p:
            days_val = 2

    # Check for origin
    origin_city = "Delhi"
    for c in ["delhi", "mumbai", "hyderabad", "bangalore", "kolkata", "chennai", "pune"]:
        if f"from {c}" in p:
            origin_city = c.capitalize()
            break

    # ── CASE A: Budget-First Discovery ("trip under 15000", "i have 20000") ──
    if budget_val or "under " in p or "budget" in p or "suggest" in p or "where can i go" in p or "recommend" in p:
        target_budget = budget_val or 15000
        matches = []
        
        # Check matching destinations
        all_dests = [
            {"dest": "Varanasi", "est_cost": 7870, "days": 4, "style": "3AC Train + Heritage Haveli", "highlight": "Ganga Aarti, Sunrise Boat, Banarasi Street Food", "best_for": "Culture & Spirituality"},
            {"dest": "Goa", "est_cost": 12500, "days": 4, "style": "Train/Flight + Beach Guesthouse", "highlight": "Beach Shacks, Fort Aguada, Seafood & Sunsets", "best_for": "Beach & Relaxation"},
            {"dest": "Jaipur", "est_cost": 6500, "days": 3, "style": "Superfast Train + Royal Haveli", "highlight": "Amer Fort, Hawa Mahal, Rawat Pyaaz Kachori", "best_for": "Royal Heritage & Palaces"},
            {"dest": "Manali", "est_cost": 9800, "days": 4, "style": "Volvo Bus + Pine Valley Resort", "highlight": "Solang Snow, Atal Tunnel, Cedar Woods", "best_for": "Himalayan Snow & Mountains"}
        ]
        
        for d in all_dests:
            if d["est_cost"] <= target_budget * 1.15:
                d["budget_fit"] = f"Under ₹{target_budget:,}"
                matches.append(d)
                
        if not matches:
            matches = all_dests[:2]
            
        return {
            "type": "budget_discovery",
            "reply": f"Here are the top budget-matched trips fitting your **₹{target_budget:,}** budget ({days_val}–4 days from {origin_city}):",
            "target_budget": target_budget,
            "origin": origin_city,
            "recommendations": matches
        }

    # ── CASE B: Specific Destination Questions ("what to eat in varanasi", "best time for goa") ──
    for city_key, data in DESTINATIONS.items():
        if city_key in p:
            if "eat" in p or "food" in p or "street food" in p or "dish" in p:
                foods_summary = ", ".join([f"{f['name']} ({f['price']})" for f in data['must_eat_foods'][:3]])
                return {
                    "type": "info",
                    "reply": f"🍲 **Must-Eat in {data['city']}:** {foods_summary}.\n\n*Top stall to visit:* {data['must_eat_foods'][0]['place']}.",
                    "action_prompt": f"Plan complete trip to {data['city']}",
                    "city": data['city']
                }
            elif "time" in p or "weather" in p or "month" in p or "season" in p:
                return {
                    "type": "info",
                    "reply": f"☀️ **Best Time to Visit {data['city']}:** {data['best_time']['recommended']}.\n\n⚠️ **When to avoid:** {data['best_time']['avoid']}.",
                    "action_prompt": f"Plan complete trip to {data['city']}",
                    "city": data['city']
                }

    # ── CASE C: General Trip Planning Request ──
    # Check if a city is mentioned to plan
    target_dest = "Varanasi"
    for c in ["varanasi", "goa", "jaipur", "manali"]:
        if c in p:
            target_dest = c.capitalize()
            break

    return {
        "type": "plan_trigger",
        "reply": f"Ready! I have formulated the complete Safar-grade day-by-day plan for **{target_dest}** from **{origin_city}** ({days_val} days).",
        "destination": target_dest,
        "origin": origin_city,
        "days": days_val,
        "budget": budget_val or 50000
    }

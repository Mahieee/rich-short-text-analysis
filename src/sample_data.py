"""
sample_data.py
--------------
Provides realistic sample entries for the categories present in the full
semantic model database (Cinemas, Fashion, Political, Health Care) that are
not included in the exported SQL snapshot.

These entries mirror the structure and style of the original dataset and are
clearly labelled as sample data in the README.
"""

import pandas as pd

SAMPLE_ENTRIES = [
    # ── Cinemas ──────────────────────────────────────────────
    ("Cinemas", "best bollywood movie 2018",
     "Padmaavat, Raazi, Andhadhun, Sanju and Badhaai Ho were among the most acclaimed "
     "Bollywood films of 2018, with Andhadhun winning the National Award for Best Hindi Film."),
    ("Cinemas", "oscar best picture 2019",
     "Green Book won the Academy Award for Best Picture at the 91st Oscars ceremony in 2019. "
     "The film directed by Peter Farrelly also won Best Original Screenplay and Best Supporting Actor."),
    ("Cinemas", "highest grossing film india",
     "Baahubali 2: The Conclusion (2017) is the highest-grossing Indian film of all time, "
     "earning over 1,800 crore rupees worldwide. It was directed by S. S. Rajamouli."),
    ("Cinemas", "who is amitabh bachchan",
     "Amitabh Bachchan is an Indian film actor, film producer, television host, occasional "
     "playback singer and former politician who is regarded as one of the greatest actors in "
     "the history of Indian cinema. He is also known as the Shahenshah of Bollywood."),
    ("Cinemas", "cannes film festival",
     "The Cannes Film Festival is an annual film festival held in Cannes, France. It previews "
     "new films of all genres including documentaries from around the world. Founded in 1946, "
     "the festival is one of the most prestigious and publicised film events in the world."),
    ("Cinemas", "director of dangal",
     "Dangal (2016) was directed by Nitesh Tiwari. The film stars Aamir Khan as Mahavir Singh "
     "Phogat, a wrestler who trains his daughters Geeta and Babita Phogat to become world-class "
     "wrestlers. It is one of the highest-grossing Indian films worldwide."),
    ("Cinemas", "netflix india original",
     "Sacred Games, Leila, Delhi Crime, and Bard of Blood are among the top Netflix India "
     "Original series. Sacred Games was the first Netflix India original series, released in 2018."),

    # ── Fashion ───────────────────────────────────────────────
    ("Fashion", "top fashion designers india",
     "India's most celebrated fashion designers include Sabyasachi Mukherjee, Manish Malhotra, "
     "Ritu Kumar, Tarun Tahiliani and Anita Dongre, known for blending traditional Indian "
     "textiles with contemporary silhouettes."),
    ("Fashion", "fashion week india",
     "Lakme Fashion Week (LFW) and Amazon India Fashion Week (AIFW) are the two premier fashion "
     "events in India. LFW is held twice a year in Mumbai and is organised by IMG Reliance "
     "in association with Lakme."),
    ("Fashion", "what is haute couture",
     "Haute couture refers to the creation of exclusive custom-fitted high-end fashion design "
     "that is constructed by hand from start to finish. It is made from high-quality, expensive "
     "and often unusual fabric, sewn with extreme attention to detail and finished by the most "
     "experienced seamstresses."),
    ("Fashion", "sustainable fashion brands",
     "Sustainable fashion brands prioritise eco-friendly materials, ethical manufacturing and "
     "fair labour practices. Global leaders include Patagonia, Stella McCartney and Eileen Fisher, "
     "while Indian brands like Pero, 11.11/eleven eleven and Doodlage lead in sustainable design."),
    ("Fashion", "vogue india editor",
     "Vogue India is a fashion and lifestyle magazine published by Conde Nast India. It was "
     "launched in 2007 and has featured prominent Indian and international celebrities on its cover."),

    # ── Political ─────────────────────────────────────────────
    ("Political", "prime minister of india 2018",
     "Narendra Modi is the Prime Minister of India. He has served as India's 14th Prime Minister "
     "since May 2014. He was previously the Chief Minister of Gujarat from 2001 to 2014. "
     "Modi is a member of the Bharatiya Janata Party (BJP)."),
    ("Political", "president of india",
     "Ram Nath Kovind is the 14th and current President of India, elected in July 2017. "
     "He served as the Governor of Bihar before being elected to the presidency. "
     "The President is the constitutional head of India."),
    ("Political", "rajya sabha lok sabha difference",
     "The Lok Sabha (House of the People) is the lower house and Rajya Sabha (Council of States) "
     "is the upper house of India's Parliament. Lok Sabha members are directly elected by the "
     "public while Rajya Sabha members are elected by state legislative assemblies."),
    ("Political", "article 370",
     "Article 370 of the Indian constitution granted special autonomous status to Jammu and "
     "Kashmir. It was revoked in August 2019. The state was bifurcated into two Union Territories: "
     "Jammu & Kashmir and Ladakh."),
    ("Political", "election commission of india",
     "The Election Commission of India is an autonomous constitutional authority responsible for "
     "administering election processes in India. Established in 1950, it is responsible for "
     "administering elections to the Lok Sabha, Rajya Sabha and State Legislative Assemblies."),
    ("Political", "G20 summit india",
     "India assumed the G20 Presidency on 1 December 2022. The G20 Leaders' Summit was held in "
     "New Delhi in September 2023. The theme of India's G20 Presidency was 'Vasudhaiva "
     "Kutumbakam' — One Earth, One Family, One Future."),

    # ── Health Care ───────────────────────────────────────────
    ("Health Care", "AIIMS india",
     "The All India Institute of Medical Sciences (AIIMS) is a group of autonomous public medical "
     "colleges of higher education. AIIMS New Delhi is the apex healthcare institute and medical "
     "college in India, established in 1956."),
    ("Health Care", "dengue symptoms",
     "Dengue fever symptoms include sudden high fever, severe headaches, pain behind the eyes, "
     "severe joint and muscle pain, nausea, vomiting, skin rash, and mild bleeding. "
     "It is transmitted by the Aedes mosquito."),
    ("Health Care", "health minister of india",
     "The Ministry of Health and Family Welfare is the Indian government ministry responsible "
     "for health policy in India. It also oversees various international health treaties and "
     "programs, medical education and family welfare programs."),
    ("Health Care", "yoga benefits",
     "Yoga improves strength, balance and flexibility, helps with back pain, eases arthritis "
     "symptoms, benefits heart health, relaxes you for better sleep, gives more energy and "
     "brighter moods and helps manage stress. It originated in ancient India."),
    ("Health Care", "calorie intake per day",
     "An ideal daily calorie intake varies depending on age, metabolism, and physical activity "
     "levels. Generally, the recommended daily calorie intake is 2,000 calories per day for "
     "women and 2,500 for men. These figures are an approximation."),
]


def get_sample_df() -> pd.DataFrame:
    """Return sample data as a DataFrame matching the semantic model schema."""
    rows = []
    for i, (cat, kw, desc) in enumerate(SAMPLE_ENTRIES, start=200):
        rows.append({
            "id": i,
            "category": cat,
            "keywords": kw,
            "description": desc,
            "keyword_length": len(kw),
            "description_length": len(desc),
            "keyword_word_count": len(kw.split()),
            "description_word_count": len(desc.split()),
        })
    return pd.DataFrame(rows)

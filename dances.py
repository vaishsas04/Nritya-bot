import sqlite3

DANCE_DATA = {
    "bharatanatyam": {
        "general_info": "Bharatanatyam is a major form of Indian classical dance that originated in Tamil Nadu. The dance is known for its graceful body movements, expressive facial expressions (abhinaya), and intricate footwork. It is one of the most popular and widely performed Indian classical dance forms globally. Its theoretical foundations trace back to the ancient Sanskrit text 'Natya Shastra,' which serves as the foundational text for all Indian classical arts.",
        "origin": "Rooted in the ancient text 'Natya Shastra,' Bharatanatyam developed in the temples of Tamil Nadu and was traditionally performed by 'devadasis' (temple dancers). It was considered a sacred art, a form of worship and spiritual expression, performed exclusively within the temple sanctums.",
        "history": "The dance form faced a significant decline during the British colonial period when it was banned. However, it was meticulously revived and brought to the stage in the 20th century by prominent figures like Rukmini Devi Arundale and E. Krishna Iyer. They standardized the repertoire, refined the style, and brought it to a global audience, transforming it from a temple art to a celebrated stage performance.",
        "costumes": "The costume for female dancers consists of a specially stitched sari, elaborate temple jewelry including necklaces, earrings, bangles, and a headpiece. The dancer also wears ankle bells (ghungroo) to emphasize the rhythmic footwork. The makeup is designed to highlight facial expressions, particularly the eyes, which are central to the storytelling.",
        "features": "Key features include a static torso, bent knees in the 'aramandi' or half-sit posture, intricate rhythmic footwork (adavus), and a sophisticated language of hand gestures (mudras) and facial expressions (abhinaya). The dance typically includes both pure dance (nritta) and expressive storytelling (nritya) components."
    },
    "kathak": {
        "general_info": "Kathak is a major genre of Indian classical dance that originated in Uttar Pradesh. It is a storytelling dance, characterized by its rapid pirouettes, complex rhythmic footwork, and expressive gestures. It is a fusion of Hindu temple dance traditions and Persian and Central Asian influences from the Mughal era.",
        "origin": "The name 'Kathak' is derived from the Sanskrit word 'Kathaka,' which means 'storyteller.' It evolved from a form of storytelling to a full-fledged dance form, with bards and dancers narrating tales from Hindu epics like the Ramayana and Mahabharata, often through song and dance.",
        "history": "Initially performed in temples, Kathak moved to the courts of Mughal emperors in North India. This shift introduced a new aesthetic, incorporating fast spins, complex rhythm patterns, and a more secular and courtly style. The dance form flourished under royal patronage, leading to the development of distinct gharanas (schools) such as Lucknow, Jaipur, and Benares.",
        "costumes": "Female dancers wear a lehenga-choli or an anarkali dress, while male dancers wear a kurta and churidar. Both wear intricate jewelry and ghungroo (ankle bells) with up to 150 bells per ankle, which are a vital part of the rhythmic performance. The costumes are often heavily embroidered, reflecting the courtly origins of the dance.",
        "features": "Highlights of Kathak include rapid pirouettes (chakkars), complex rhythmic patterns created by footwork (tatkar), and a strong emphasis on expressive mime (bhava) to convey stories. The dance is performed to a backdrop of Hindustani classical music, with a tabla player providing the rhythmic accompaniment."
    },
    "kathakali": {
        "general_info": "Kathakali is a major form of classical Indian dance-drama from Kerala. It is a powerful and dramatic form of storytelling, distinguished by its elaborate makeup, colorful costumes, and highly stylized gestures and movements. It is a synthesis of different folk and classical arts of Kerala.",
        "origin": "Kathakali emerged in the 17th century in Kerala, blending elements of ancient ritual theatre, folk arts, and classical dance. It is often based on Hindu epics like the Ramayana and Mahabharata. The dance form is a visual spectacle, designed to narrate mythological stories to a wide audience.",
        "history": "This art form has a rich history of development from various regional dance forms and has been refined over centuries, with strict rules governing the makeup and costume to represent different character types. It was traditionally performed as a nocturnal open-air performance in temple precincts, often lasting the entire night.",
        "costumes": "The costumes are grand and voluminous, with a large, ornate headgear (kiritam), painted wooden masks, and vibrant skirts. The intricate facial makeup, called 'chutti,' is a key visual element, with different colors symbolizing different character traits. Green is for noble characters, while black is for evil or negative ones.",
        "features": "The most striking features are the stylized makeup and costumes, a dramatic style of acting (abhinaya), and a highly developed language of hand gestures (mudras) and facial expressions. The dancers do not speak; the stories are narrated by vocalists, and the performers communicate entirely through their elaborate body and facial movements."
    },
    "odissi": {
        "general_info": "Odissi is a major ancient Indian classical dance from Odisha. It is known for its sculpturesque poses (tribhangi), graceful movements, and emphasis on spirituality. It is characterized by its fluid torso movements and sensuousness, making it distinct from other classical forms.",
        "origin": "Originating in the temples of Odisha, Odissi is believed to be the oldest surviving classical dance form. Its poses are inspired by the sculptures found on the walls of temples like Konark and Puri, which are filled with graceful and lyrical dance postures. It was traditionally performed by 'maharis' (temple dancers).",
        "history": "Like other forms, Odissi also saw a decline but was revived in the mid-20th century by a group of dedicated scholars and dancers. They reconstructed the form based on temple sculptures, paintings, and ancient manuscripts, bringing it back to life as a vibrant stage art. It received classical status in 1958.",
        "costumes": "The costume includes a special sari, usually in vibrant colors like maroon or blue, and elaborate silver jewelry. The dancer's hair is tied in a bun and decorated with a flower garland, and a special headdress (tahia) is worn. The silver jewelry, unique to Odissi, is intricate and symbolic.",
        "features": "The dance is characterized by the 'tribhangi' posture (triple-bend of the body), fluid torso movements, and a lyrical, sensual style. The key expressive form is 'lasya,' emphasizing grace and feminine beauty. It also includes intricate rhythmic footwork and a deep sense of devotion, often narrating stories of Lord Jagannath or Krishna."
    },
    "manipuri": {
        "general_info": "Manipuri is one of the eight major Indian classical dance forms, originating from Manipur. The dance is characterized by its smooth and fluid movements, often depicting the life of Radha and Krishna. It is deeply devotional and gentle, distinct from the vigorous styles of other classical dances.",
        "origin": "Manipuri dance is a deeply spiritual dance form with its roots in the ceremonial dances of ancient Manipur, often associated with the Vaishnavite cult of Hinduism. It is central to the rituals and festivals of the Manipuri people and is known for its graceful, trance-like quality.",
        "history": "The dance form developed and flourished in the courts and temples of Manipur and was patronized by the Manipuri kings, who formalized its structure and style. It was heavily influenced by the arrival of Vaishnavism in the 15th century, with many dance dramas created to depict the 'Ras Lila' of Radha and Krishna.",
        "costumes": "The costume is particularly unique and visually striking. The female dancers wear a 'kumil' (a stiff, cylindrical skirt) adorned with intricate mirror work and embroidery, a velvet blouse, and a transparent veil. The male dancers wear a dhoti, turban, and a garland. The costumes are designed to enhance the fluid movements of the dance.",
        "features": "The movements are graceful and fluid, with no abrupt jerks. It is a soft dance, emphasizing devotional themes and gentle, swaying body movements. The dancers' feet are not struck on the ground forcefully, and the entire body moves in a subtle, continuous flow. The music is characterized by the 'Pung' (drum) and traditional cymbals."
    },
    "mohiniyattam": {
        "general_info": "Mohiniyattam is a classical dance form from Kerala. It is a graceful and gentle solo dance performed by women, characterized by swaying body movements and a focus on subtle expressions. It is often called the 'dance of the enchantress' due to its delicate and feminine style.",
        "origin": "Mohiniyattam literally means 'dance of the enchantress.' Its origins can be traced to the ancient temples of Kerala, and it is closely related to the traditional dance forms of the region. It is said to be a fusion of the grace of Bharatanatyam and the vigor of Kathakali, resulting in a unique lyrical style.",
        "history": "The dance form was developed and refined during the reign of Maharaja Swathi Thirunal in the 19th century and has since been a prominent classical dance of Kerala. It was also revived in the 20th century by prominent gurus who worked to codify its repertoire and bring it to a wider audience, ensuring its place as a major classical form.",
        "costumes": "The traditional costume is a white or off-white sari with a golden border, worn in a unique pleated fashion. The dancer wears minimal jewelry, a simple hair bun (Kooda) decorated with jasmine flowers, and a golden waistband. The simplicity of the costume emphasizes the dancer's natural grace and movements.",
        "features": "The most prominent features are the elegant, undulating body movements, a gentle and graceful style, and a focus on expressions (abhinaya) to narrate stories of love and devotion, particularly of a woman's longing for her beloved. The dance uses a swaying motion from side to side, giving it a distinctive fluid character."
    },
    "sattriya": {
        "general_info": "Sattriya is a major Indian classical dance form from Assam. It is a dance-drama tradition that is known for its intricate hand gestures and expressive movements, often based on mythological stories. It has a spiritual and devotional character, as it was founded for religious purposes.",
        "origin": "Sattriya dance was established in the 15th century by the great saint Srimanta Sankardeva in the 'sattras' (monasteries) of Assam as a part of his Vaishnavite religious movement. The dance was intended to be a form of worship and a way to convey spiritual messages to the common people through a visually appealing medium.",
        "history": "The dance form remained confined to the monasteries for centuries, performed only by male monks as a part of their daily rituals. It was not until the 20th century that it was performed outside the monastic environment and was recognized as a classical dance in the year 2000. This recognition brought it to the national and international stage.",
        "costumes": "The traditional costume is made of Pat silk, with male dancers wearing a dhoti and chadar and female dancers wearing a ghuri (skirt) and chadar. The costumes are often brightly colored, and the dancers wear simple jewelry. The design and motifs of the costumes are traditional and reflect the culture of Assam.",
        "features": "Sattriya dance includes both male and female dance styles. The key features are its rhythmic syllables (bols), lively footwork, and a blend of emotional expressions (bhava) and narrative storytelling. It also incorporates unique hand gestures and movements from Assamese folk dances, making it a distinct and vibrant classical form."
    },
    "kuchipudi": {
        "general_info": "Kuchipudi is a classical dance form from Andhra Pradesh. It is known for its fast footwork, dramatic characterization, and expressive storytelling through a combination of song and dance. It is a vibrant and energetic dance form that combines elements of both pure dance and acting.",
        "origin": "Kuchipudi originated as a dance-drama from a small village named Kuchipudi in Andhra Pradesh. It evolved from a group of Brahmin dancers who performed in temples. The dance was created to tell stories from the Hindu scriptures and was traditionally performed by a troupe of male dancers.",
        "history": "The dance form was formalized by the 17th-century ascetic and choreographer Siddhendra Yogi, who codified its techniques and established it as a significant dance-drama tradition. He is credited with writing the 'Bhamakalapam,' which became a foundational text for the Kuchipudi repertoire. The dance was later performed by both male and female artists.",
        "costumes": "Female dancers wear a sari with a pleated fan, along with a waistband and specific jewelry like the 'kuchipudi mala.' Dancers often apply specific makeup to enhance their expressions. The costume is designed to be visually appealing and allow for the energetic movements and poses of the dance form.",
        "features": "A unique feature of Kuchipudi is the 'tarangam,' where the dancer performs on a brass plate with a pot of water on their head, showcasing their balance and skill. The dance is characterized by its quick and intricate footwork, graceful body movements, and dramatic expressions. It often includes a 'daruvu' at the beginning of the performance, a short dance sequence to introduce the characters."
    }
}

def create_database():
    
    try:
        conn = sqlite3.connect('dances.db')
        cursor = conn.cursor()

        cursor.execute("DROP TABLE IF EXISTS dances")

        cursor.execute('''
            CREATE TABLE dances (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL UNIQUE,
                general_info TEXT,
                origin TEXT,
                history TEXT,
                costumes TEXT,
                features TEXT
            )
        ''')

        data_to_insert = []
        for dance, info in DANCE_DATA.items():
            data_to_insert.append((
                dance,
                info.get("general_info"),
                info.get("origin"),
                info.get("history"),
                info.get("costumes"),
                info.get("features")
            ))

        cursor.executemany("INSERT INTO dances (name, general_info, origin, history, costumes, features) VALUES (?, ?, ?, ?, ?, ?)", data_to_insert)
        conn.commit()
        print("Database created and populated successfully with detailed information!")

    except sqlite3.Error as e:
        print(f"Database error: {e}")
    finally:
        if conn:
            conn.close()

if __name__ == "__main__":
    create_database()
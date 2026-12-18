"""Kosmetika do‘koni: boshlang‘ich matn, katalog va savol-javoblar.

Admin panelda profil, katalog yoki savollar kiritilsa, saytda o‘shalar ko‘rinadi.
Narxlar namuna sifatida berilgan: ishga tushirishdan oldin haqiqiysiga almashtiring.
"""

# items: (nomi, tavsifi, narxi, bo‘limi, qisqa ma’lumot)   faq: (savol, javob)
SITE = {'slug': 'cosmetics-store',
 'title': 'Kosmetika do‘koni',
 'category': 'Teri, soch parvarishi va atirlar',
 'color': '#8a2160',
 'hero': 'Teringizga keraklisini bilib oling, ortiqchasini olmang',
 'description': 'Yuz va soch parvarishi, quyoshdan himoya va atirlar. Teri turingizga mos parvarishni maslahatchi bilan tanlang.',
 'phone': '+998 90 000 00 00',
 'address': 'Toshkent shahri',
 'hours': 'Har kuni, 10:00–20:00',
 'fonts': 'family=Gloock&family=Figtree:wght@400;500;700',
 'payments': True,
 'has_script': True,
 'labels': {'catalog': 'Mahsulotlar',
            'cta': 'Maslahat olish',
            'item': 'So‘rash',
            'contact': 'Buyurtma yoki maslahat',
            'contact_text': 'Mahsulot nomini yoki teri turingizni yozing. Maslahatchi mos variantni tavsiya qiladi.',
            'catalog_text': 'Hamma mahsulotlar sertifikatlangan. Mavjudligini buyurtmada tekshiramiz.',
            'details': 'Qaysi mahsulot?',
            'submit': 'So‘rovni yuborish',
            'faq': 'Ko‘p so‘raladigan savollar',
            'visit': 'Do‘konda sinab ko‘ring',
            'visit_text': 'Testerlar bor. Maslahatchi teri turingizni aniqlashga yordam beradi.',
            'search': 'Krem, shampun, atir...',
            'note': ''},
 'items': [('Yumshoq yuvish geli', 'Terini quritmaydigan, sezgir teri uchun ham.', '95 000 so‘m', 'Yuz parvarishi', '150 ml'),
           ('Namlovchi krem', 'Seramidli, kunduz va kechasi uchun.', '140 000 so‘m', 'Yuz parvarishi', '50 ml'),
           ('SPF 50 quyosh kremi', 'Yengil, oq iz qoldirmaydi.', '160 000 so‘m', 'Yuz parvarishi', '50 ml'),
           ('Niatsinamidli zardob', 'Yog‘lanish va kengaygan teshikchalar uchun.', '180 000 so‘m', 'Yuz parvarishi', '30 ml'),
           ('Quruq soch uchun shampun', 'Sulfatsiz, yumshoq formula.', '85 000 so‘m', 'Soch', '250 ml'),
           ('Soch niqobi', 'Haftada 1–2 marta, chuqur namlash.', '110 000 so‘m', 'Soch', '200 ml'),
           ('Gulli atir', 'Pion va nok notalari.', '450 000 so‘m', 'Atirlar', '50 ml'),
           ('Yog‘ochli atir', 'Sandal va kedr notalari.', '520 000 so‘m', 'Atirlar', '50 ml')],
 'faq': [('Teri turimni qanday bilaman?',
          'Yuzni yuvib, 1 soat hech narsa surtmang. Tortilish sezilsa quruq, peshona va burunda yaltirash bo‘lsa aralash, butun yuz yaltirasa yog‘li '
          'teri.'),
         ('Mahsulot to‘g‘ri kelmasa qaytaraman?',
          'Ochilmagan mahsulotni 14 kun ichida qaytarish mumkin. Ochilgan mahsulot qaytarilmaydi, shuning uchun avval tester bilan sinab ko‘ring.'),
         ('Atirlarni sinab ko‘rsam bo‘ladimi?', 'Ha, do‘konda testerlar bor. Buyurtma bilan 2 ml namunani ham so‘rashingiz mumkin.')]}

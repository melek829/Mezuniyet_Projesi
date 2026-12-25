import datetime
import json
import os
import random
from zoneinfo import ZoneInfo

import discord
from discord.ext import commands


DISCORD_TOKEN = "Senin_Tokenin"
DOSYA_ADI = "veriler.json"
ISTANBUL_TZ = ZoneInfo("Europe/Istanbul")
SORU_PUANI = 30

# (en az puan, simge, unvan, rozet rengi) - buyukten kucuge sirali
SEVIYELER = [
    (1000, "🌳", "Orman Bekçisi", "00695c"),
    (500, "🌲", "Orman Dostu", "1b5e20"),
    (250, "🌿", "Genç Ağaç", "2e7d32"),
    (100, "🌱", "Filiz", "558b2f"),
    (0, "🌰", "Tohum", "6d4c41"),
]


gorev_listesi = [
    {
        "gorev": "Kısa mesafeli bir yere araçla değil yürüyerek git",
        "puan": 30,
        "onlenen": "Tebrikler! Egzozdan gelecek gereksiz karbon salınımını önledin ve havanın daha temiz kalmasına katkı sağladın."
    },
    {
        "gorev": "Kullanılmayan odanın ışığını kapat",
        "puan": 10,
        "onlenen": "Tebrikler! Boşa elektrik tüketimini ve enerji üretiminden kaynaklı ek emisyonu önledin."
    },
    {
        "gorev": "Dişini fırçalarken veya elini yıkarken boşa akan suyu kapat",
        "puan": 10,
        "onlenen": "Tebrikler! Boşa akacak temiz suyun israfını önledin."
    },
    {
        "gorev": "Yemek yerken tabağına yiyebileceğin kadar yemek al",
        "puan": 15,
        "onlenen": "Tebrikler! Yenebilecek gıdanın çöpe gitmesini ve üretiminde harcanan kaynakların boşa çıkmasını önledin."
    },
    {
        "gorev": "Herhangi bir yerde gördüğün kurumuş bir bitkiyi sula",
        "puan": 15,
        "onlenen": "Tebrikler! Bir bitkinin susuz kalmasını önledin ve yeşil alanların korunmasına katkı sağladın."
    },
    {
        "gorev": "Dikime izin verilen uygun bir yere fidan dik",
        "puan": 25,
        "onlenen": "Tebrikler! Havadaki karbonu tutacak ve canlılara yuva olacak bir ağacın yolunu açtın."
    },
    {
        "gorev": "Çöplerini kağıt, cam, plastik, metal gibi türlere göre ayrıştır",
        "puan": 20,
        "onlenen": "Tebrikler! Geri dönüştürülebilecek atıkların boşa gitmemesini sağladın."
    },
    {
        "gorev": "Bireysel araç kullanmak yerine toplu taşıma kullan",
        "puan": 25,
        "onlenen": "Tebrikler! Trafikteki araç yoğunluğunu ve kişi başı karbon salınımını azalttın."
    },
    {
        "gorev": "Tek kullanımlık plastik poşet yerine bez çanta kullan",
        "puan": 20,
        "onlenen": "Tebrikler! Plastik atık oluşumunu ve doğada çok uzun süre kalacak bir kirliliği önledin."
    },
    {
        "gorev": "Tek kullanımlık pet şişe yerine matara kullan",
        "puan": 15,
        "onlenen": "Tebrikler! Tek kullanımlık şişe kaynaklı plastik atık oluşumunu önledin."
    },
    {
        "gorev": "Kısa süreli duş al",
        "puan": 15,
        "onlenen": "Tebrikler! Temiz su ve suyu ısıtmak için harcanan enerji israfını önledin."
    },
    {
        "gorev": "Şarj aletini işin bitince prizden çek",
        "puan": 10,
        "onlenen": "Tebrikler! Gereksiz enerji harcanmasını önledin."
    },
    {
        "gorev": "Kağıtların iki yüzünü de kullan",
        "puan": 10,
        "onlenen": "Tebrikler! Gereksiz kağıt tüketimini ve ağaç kesimi baskısını azalttın."
    },
    {
        "gorev": "Atık pilleri geri dönüşüm kutusuna at",
        "puan": 20,
        "onlenen": "Tebrikler! Ağır metallerin toprağa ve yeraltı sularına karışmasını önledin."
    },
    {
        "gorev": "Bisiklet veya scooter kullan",
        "puan": 20,
        "onlenen": "Tebrikler! Motorlu taşıt emisyonunu ve gereksiz yakıt tüketimini önledin."
    },
    {
        "gorev": "Bir kıyafetini tamir edip yeniden kullan",
        "puan": 15,
        "onlenen": "Tebrikler! Yeni tekstil üretiminde harcanan su ve boya kirliliğini azalttın."
    },
    {
        "gorev": "Buzdolabının kapağını uzun süre açık bırakma",
        "puan": 10,
        "onlenen": "Tebrikler! Soğuk havanın kaçmasını ve fazladan enerji harcanmasını önledin."
    },
    {
        "gorev": "Eski kitap veya eşyalarını başkasıyla paylaş",
        "puan": 15,
        "onlenen": "Tebrikler! Kullanılabilir eşyaların erken çöpe gitmesini önledin."
    },
    {
        "gorev": "Yemek yaparken tencerenin kapağını kapalı tut",
        "puan": 10,
        "onlenen": "Tebrikler! Isı kaybını önledin ve yemeği daha az enerjiyle pişirdin."
    },
    {
        "gorev": "Yerde gördüğün küçük bir çöpü toplayıp çöp kutusuna at",
        "puan": 15,
        "onlenen": "Tebrikler! Çöplerin dere ve denizlere ulaşıp kirlilik yaratmasını önledin."
    },
    {
        "gorev": "Pet şişe veya damacana yerine arıtılmış musluk suyu iç",
        "puan": 15,
        "onlenen": "Tebrikler! Ambalajlı sudan kaynaklanan plastik tüketimini azalttın."
    },
    {
        "gorev": "Alışverişte yerel ve mevsiminde yetişen meyve sebze seç",
        "puan": 20,
        "onlenen": "Tebrikler! Taşıma ve depolamadan doğan karbon salınımını azalttın."
    },
    {
        "gorev": "Kıyafetlerini soğuk suda ve makine tam doluyken yıka",
        "puan": 15,
        "onlenen": "Tebrikler! Gereksiz elektrik ve su tüketimini önledin."
    },
    {
        "gorev": "Bilgisayar veya televizyonu işin bitince tamamen kapat",
        "puan": 10,
        "onlenen": "Tebrikler! Bekleme modundaki gizli elektrik tüketimini engelledin."
    },
    {
        "gorev": "Kargo kutularını veya cam kavanozları tekrar kullan",
        "puan": 15,
        "onlenen": "Tebrikler! Yeni ambalaj için gereken hammadde ve enerjiden tasarruf ettin."
    },
    {
        "gorev": "Islak mendil yerine yıkanabilir bez veya mendil kullan",
        "puan": 15,
        "onlenen": "Tebrikler! Doğada zor çözünen atıkların birikmesini önledin."
    },
    {
        "gorev": "Kısa mesafelerde asansör yerine merdiven kullan",
        "puan": 10,
        "onlenen": "Tebrikler! Elektrik tüketimini azalttın ve sağlığına da katkı verdin."
    },
    {
        "gorev": "Artan yemekleri buzdolabında saklayıp ertesi gün değerlendir",
        "puan": 15,
        "onlenen": "Tebrikler! Gıda israfını ve çöp sahalarındaki metan salınımını önledin."
    },
    {
        "gorev": "Kızartma yağını lavaboya dökmek yerine atık yağ noktasına bırak",
        "puan": 25,
        "onlenen": "Tebrikler! Suların kirlenmesini ve boruların tıkanmasını önledin."
    },
    {
        "gorev": "Arkadaşına veya sınıfına bir iklim ya da ağaç bilgisi anlat",
        "puan": 15,
        "onlenen": "Tebrikler! Farkındalığı yayarak doğanın korunmasına katkı sağladın."
    },
    {
        "gorev": "Gündüz lamba yakmak yerine perdeleri açıp gün ışığından yararlan",
        "puan": 10,
        "onlenen": "Tebrikler! Aydınlatma için harcanan elektriği azalttın."
    },
    {
        "gorev": "Bulaşık makinesini tam dolmadan çalıştırma",
        "puan": 15,
        "onlenen": "Tebrikler! Su ve elektrik israfını önledin."
    },
    {
        "gorev": "Damlatan bir musluğu bir yetişkine veya yetkiliye bildir",
        "puan": 20,
        "onlenen": "Tebrikler! Damla damla boşa giden suyun önüne geçtin."
    },
    {
        "gorev": "Sebze ve meyve yıkama suyuyla çiçekleri sula",
        "puan": 15,
        "onlenen": "Tebrikler! Suyu ikinci kez kullanarak tasarruf ettin."
    },
    {
        "gorev": "Tek kullanımlık bardak yerine kendi kupanı kullan",
        "puan": 15,
        "onlenen": "Tebrikler! Bardak atığı oluşmasını önledin."
    },
    {
        "gorev": "İçeceğini pipetsiz iç",
        "puan": 10,
        "onlenen": "Tebrikler! Gereksiz bir tek kullanımlık atığı önledin."
    },
    {
        "gorev": "Bir öğününü tamamen bitkisel besinlerden seç",
        "puan": 20,
        "onlenen": "Tebrikler! Genellikle daha düşük karbon ayak izi olan bir öğün tercih ettin."
    },
    {
        "gorev": "Alışverişe çıkmadan önce ihtiyaç listesi hazırla",
        "puan": 10,
        "onlenen": "Tebrikler! Gereksiz alışverişi ve israfı azalttın."
    },
    {
        "gorev": "Evdeki gıdaların son tüketim tarihlerini kontrol et ve yakın olanı öne al",
        "puan": 15,
        "onlenen": "Tebrikler! Gıdaların unutulup çöpe gitmesini önledin."
    },
    {
        "gorev": "Kullanmadığın kıyafetleri ihtiyacı olanlara bağışla",
        "puan": 20,
        "onlenen": "Tebrikler! Kıyafetlere ikinci bir hayat verdin."
    },
    {
        "gorev": "Bozuk bir elektronik eşyayı elektronik atık noktasına götür",
        "puan": 25,
        "onlenen": "Tebrikler! Zararlı maddelerin doğaya karışmasını önledin ve değerli metalleri geri kazandırdın."
    },
    {
        "gorev": "Süresi geçmiş ilaçları eczanedeki veya sağlık kurumundaki atık kutusuna bırak",
        "puan": 20,
        "onlenen": "Tebrikler! İlaç kalıntılarının sulara karışmasını önledin."
    },
    {
        "gorev": "Kışın pencereyi açık bırakmak yerine kısa süreli havalandır",
        "puan": 10,
        "onlenen": "Tebrikler! Isı kaybını ve yakıt tüketimini azalttın."
    },
    {
        "gorev": "Üşüdüğünde ısıtmayı artırmadan önce kalın bir şeyler giy",
        "puan": 15,
        "onlenen": "Tebrikler! Isınma için harcanan enerjiyi azalttın."
    },
    {
        "gorev": "Çamaşırları kurutma makinesi yerine askıda kurut",
        "puan": 15,
        "onlenen": "Tebrikler! Kurutma için harcanacak elektriği tasarruf ettin."
    },
    {
        "gorev": "Gereksiz e-postaları ve büyük dosyaları sil",
        "puan": 10,
        "onlenen": "Tebrikler! Veri depolama için harcanan enerjiyi azaltmaya katkı sağladın."
    },
    {
        "gorev": "Bir faturanı kağıt yerine dijital olarak almaya başla",
        "puan": 15,
        "onlenen": "Tebrikler! Kağıt ve dağıtım kaynaklı tüketimi azalttın."
    },
    {
        "gorev": "Balkona veya pencere önüne bir saksı bitki ek",
        "puan": 20,
        "onlenen": "Tebrikler! Yaşadığın yere yeşillik kattın."
    },
    {
        "gorev": "Kuşlar ve sokak hayvanları için temiz bir su kabı koy",
        "puan": 15,
        "onlenen": "Tebrikler! Canlıların suya ulaşmasına yardımcı oldun."
    },
    {
        "gorev": "Dışarıda yemek yerken gereksiz peçete ve plastik çatal alma",
        "puan": 10,
        "onlenen": "Tebrikler! Kullanılmadan çöpe gidecek atıkları önledin."
    }
]


soru_listesi = [
    {
        "soru": "Atık yağları lavaboya dökmek en çok neye zarar verir?",
        "secenekler": ["Su kaynaklarını kirletir", "Toprağı gübreler", "Havayı soğutur"],
        "dogru": "Su kaynaklarını kirletir"
    },
    {
        "soru": "Bekleme modundaki elektronik cihazlar ne yapar?",
        "secenekler": ["Gizli elektrik tüketir", "Oksijen üretir", "Pili yeniler"],
        "dogru": "Gizli elektrik tüketir"
    },
    {
        "soru": "Gıda israfını azaltmanın pratik yolu hangisidir?",
        "secenekler": ["Yiyebileceğin kadar almak", "Artan yemeği hemen atmak", "Buzdolabını açık bırakmak"],
        "dogru": "Yiyebileceğin kadar almak"
    },
    {
        "soru": "Hangi ulaşım tercihi daha az karbon salar?",
        "secenekler": ["Yürümek", "Tek başına araç sürmek", "Motoru rölantide bekletmek"],
        "dogru": "Yürümek"
    },
    {
        "soru": "Kağıtların iki yüzünü de kullanmak neyi azaltır?",
        "secenekler": ["Ağaç kesim baskısını", "Güneş ışığını", "Rüzgar hızını"],
        "dogru": "Ağaç kesim baskısını"
    },
    {
        "soru": "Hangisi sera gazıdır?",
        "secenekler": ["Karbondioksit", "Argon", "Helyum"],
        "dogru": "Karbondioksit"
    },
    {
        "soru": "Hangisi yenilenebilir enerji kaynağıdır?",
        "secenekler": ["Rüzgar", "Kömür", "Doğal gaz"],
        "dogru": "Rüzgar"
    },
    {
        "soru": "Cam atıklar hangi renk geri dönüşüm kutusuna atılır?",
        "secenekler": ["Yeşil", "Mavi", "Sarı"],
        "dogru": "Yeşil"
    },
    {
        "soru": "Kağıt atıklar genellikle hangi renk kutuya atılır?",
        "secenekler": ["Mavi", "Yeşil", "Gri"],
        "dogru": "Mavi"
    },
    {
        "soru": "Çöp sahasında çürüyen gıdalar en çok hangi gazı çıkarır?",
        "secenekler": ["Metan", "Neon", "Helyum"],
        "dogru": "Metan"
    },
    {
        "soru": "Ağaçlar fotosentez sırasında hangi gazı alır?",
        "secenekler": ["Karbondioksit", "Azot", "Hidrojen"],
        "dogru": "Karbondioksit"
    },
    {
        "soru": "Atık piller nereye atılmalıdır?",
        "secenekler": ["Atık pil kutusuna", "Evsel çöpe", "Toprağa"],
        "dogru": "Atık pil kutusuna"
    },
    {
        "soru": "Plastiklerin parçalanmasıyla oluşan küçük parçalara ne denir?",
        "secenekler": ["Mikroplastik", "Kompost", "Humus"],
        "dogru": "Mikroplastik"
    },
    {
        "soru": "Meyve sebze artıklarından elde edilen doğal gübreye ne denir?",
        "secenekler": ["Kompost", "Asfalt", "Çimento"],
        "dogru": "Kompost"
    },
    {
        "soru": "Karbon ayak izi neyi ifade eder?",
        "secenekler": ["Yol açtığımız sera gazı miktarını", "Ayakkabımızın numarasını", "Ormandaki ağaç sayısını"],
        "dogru": "Yol açtığımız sera gazı miktarını"
    },
    {
        "soru": "Hangisi evde su tasarrufu sağlar?",
        "secenekler": ["Kısa duş almak", "Musluğu açık bırakmak", "Yarım makine çamaşır yıkamak"],
        "dogru": "Kısa duş almak"
    },
    {
        "soru": "Hangi ampul aynı ışık için daha az elektrik harcar?",
        "secenekler": ["LED ampul", "Akkor ampul", "Halojen ampul"],
        "dogru": "LED ampul"
    },
    {
        "soru": "Dünya Çevre Günü hangi tarihtedir?",
        "secenekler": ["5 Haziran", "23 Nisan", "29 Ekim"],
        "dogru": "5 Haziran"
    },
    {
        "soru": "Dünya Su Günü hangi tarihtedir?",
        "secenekler": ["22 Mart", "1 Mayıs", "10 Kasım"],
        "dogru": "22 Mart"
    },
    {
        "soru": "Küresel ısınmanın sonuçlarından biri hangisidir?",
        "secenekler": ["Deniz seviyesinin yükselmesi", "Buzulların büyümesi", "Kuraklığın tamamen bitmesi"],
        "dogru": "Deniz seviyesinin yükselmesi"
    }
]


intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)


def simdiki_zaman():
    return datetime.datetime.now(ISTANBUL_TZ)


def bugun_str():
    return simdiki_zaman().strftime("%d.%m.%Y")


def hafta_kodu_str():
    return simdiki_zaman().strftime("%G-W%V")


def verileri_oku():
    if not os.path.exists(DOSYA_ADI):
        return {}
    try:
        with open(DOSYA_ADI, "r", encoding="utf-8") as dosya:
            veri = json.load(dosya)
        if isinstance(veri, dict):
            return veri
    except ValueError as hata:
        print("Veri dosyasi okunamadi:", hata)

    yedek_adi = DOSYA_ADI + ".bozuk"
    try:
        os.replace(DOSYA_ADI, yedek_adi)
    except OSError as hata:
        print("Bozuk dosya yedeklenemedi:", hata)
    return {}


def verileri_kaydet(veri):
    gecici_dosya = DOSYA_ADI + ".tmp"
    with open(gecici_dosya, "w", encoding="utf-8") as dosya:
        json.dump(veri, dosya, ensure_ascii=False, indent=4)
    os.replace(gecici_dosya, DOSYA_ADI)


def seviye_bul(puan):
    for en_az, simge, unvan, renk in SEVIYELER:
        if puan >= en_az:
            return simge, unvan, renk
    return SEVIYELER[-1][1:]


def unvan_bul(puan):
    simge, unvan, _ = seviye_bul(puan)
    return simge + " " + unvan


def shields_metni_kacir(metin):
    degisimler = [
        ("ç", "c"), ("Ç", "C"),
        ("ğ", "g"), ("Ğ", "G"),
        ("ı", "i"), ("İ", "I"),
        ("ö", "o"), ("Ö", "O"),
        ("ş", "s"), ("Ş", "S"),
        ("ü", "u"), ("Ü", "U")
    ]
    for eski, yeni in degisimler:
        metin = metin.replace(eski, yeni)

    metin = metin.replace("%", "%25")
    metin = metin.replace("-", "--")
    metin = metin.replace("_", "__")
    return metin.replace(" ", "%20")


def rozet_ekle(kart, puan):
    _, unvan, renk = seviye_bul(puan)
    etiket = shields_metni_kacir(unvan) + "-" + str(puan) + "%20PUAN-" + renk
    kart.set_image(url="https://raster.shields.io/badge/" + etiket + "?style=for-the-badge")


def puan_alanlari_ekle(kart, puan):
    kart.add_field(name="Toplam Puan", value=str(puan) + " Puan", inline=True)
    kart.add_field(name="Fidan Hedefi", value=str(puan // 100) + " Fidan", inline=True)
    rozet_ekle(kart, puan)


def puan_ekle(veri, kullanici_id, isim, puan, tarih_alani):
    kisi = veri.setdefault(kullanici_id, {"puan": 0, "haftalar": {}})
    if not isinstance(kisi, dict):
        kisi = {"puan": 0, "haftalar": {}}
        veri[kullanici_id] = kisi

    hafta = hafta_kodu_str()
    haftalar = kisi.setdefault("haftalar", {})
    if not isinstance(haftalar, dict):
        haftalar = {}
        kisi["haftalar"] = haftalar

    kisi["isim"] = isim
    kisi["puan"] = kisi.get("puan", 0) + puan
    kisi[tarih_alani] = bugun_str()
    haftalar[hafta] = haftalar.get(hafta, 0) + puan
    return kisi["puan"]


class SureliGorunum(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=180)
        self.message = None

    def butonlari_kapat(self):
        for oge in self.children:
            oge.disabled = True

    async def on_timeout(self):
        self.butonlari_kapat()
        if self.message is not None:
            try:
                await self.message.edit(view=self)
            except discord.HTTPException:
                pass


class GorevButonu(SureliGorunum):
    def __init__(self, secilen_gorev, sahip_id):
        super().__init__()
        self.secilen_gorev = secilen_gorev
        self.sahip_id = sahip_id
        self.tamamlandi = False

    @discord.ui.button(label="Görevi Tamamladım", style=discord.ButtonStyle.success)
    async def tamamla(self, interaction: discord.Interaction, button: discord.ui.Button):
        if interaction.user.id != self.sahip_id:
            await interaction.response.send_message(
                "Bu görev kartı sana ait değil. Kendi görevin için !gorev yaz.",
                ephemeral=True
            )
            return

        if self.tamamlandi:
            await interaction.response.send_message("Bu görev zaten tamamlandı.", ephemeral=True)
            return

        self.tamamlandi = True
        self.butonlari_kapat()

        veri = verileri_oku()
        kazanilan = self.secilen_gorev["puan"]
        yeni_puan = puan_ekle(
            veri,
            str(interaction.user.id),
            interaction.user.display_name,
            kazanilan,
            "son_tarih"
        )
        verileri_kaydet(veri)

        kart = discord.Embed(
            title="Görev Tamamlandı",
            description=self.secilen_gorev["onlenen"],
            color=discord.Color.green()
        )
        kart.add_field(name="Tamamlanan Görev", value=self.secilen_gorev["gorev"], inline=False)
        kart.add_field(name="Kazanılan Puan", value="+" + str(kazanilan) + " Puan", inline=True)
        kart.add_field(name="Güncel Unvanın", value=unvan_bul(yeni_puan), inline=True)
        puan_alanlari_ekle(kart, yeni_puan)
        kart.set_footer(text="Tarih: " + bugun_str())

        await interaction.response.edit_message(embed=kart, view=self)


class SoruButonu(SureliGorunum):
    def __init__(self, secilen_soru):
        super().__init__()
        self.dogru = secilen_soru["dogru"]

        for secenek in random.sample(secilen_soru["secenekler"], 3):
            buton = discord.ui.Button(label=secenek, style=discord.ButtonStyle.primary)
            buton.callback = self.cevap_fonksiyonu(secenek)
            self.add_item(buton)

    def cevap_fonksiyonu(self, secenek):
        async def cevap_ver(interaction: discord.Interaction):
            kullanici_id = str(interaction.user.id)
            veri = verileri_oku()

            kisi = veri.get(kullanici_id, {})
            if isinstance(kisi, dict) and kisi.get("son_soru_tarihi") == bugun_str():
                await interaction.response.send_message(
                    "Bugünkü soru puanını zaten aldın! Yarın tekrar gel.",
                    ephemeral=True
                )
                return

            if secenek != self.dogru:
                await interaction.response.send_message("Yanlış şık oldu, tekrar dene!", ephemeral=True)
                return

            yeni_puan = puan_ekle(
                veri,
                kullanici_id,
                interaction.user.display_name,
                SORU_PUANI,
                "son_soru_tarihi"
            )
            verileri_kaydet(veri)
            self.butonlari_kapat()

            kart = discord.Embed(
                title="Doğru Cevap! +" + str(SORU_PUANI) + " Puan",
                description="Güncel Unvanın: " + unvan_bul(yeni_puan),
                color=discord.Color.green()
            )
            puan_alanlari_ekle(kart, yeni_puan)
            await interaction.response.edit_message(embed=kart, view=self)

        return cevap_ver


@bot.event
async def on_ready():
    print("Orman İzci aktif oldu:", bot.user)


@bot.command(name="gorev")
async def gorev_komutu(ctx):
    secilen = random.choice(gorev_listesi)

    kart = discord.Embed(
        title="Sana Özel İklim Görevi",
        description="Görev: " + secilen["gorev"],
        color=discord.Color.teal()
    )
    kart.add_field(name="Ödül Puanı", value="+" + str(secilen["puan"]) + " Puan", inline=True)
    kart.add_field(name="Tarih", value=bugun_str(), inline=True)

    gorunum = GorevButonu(secilen, ctx.author.id)
    gorunum.message = await ctx.send(embed=kart, view=gorunum)


@bot.command(name="soru")
async def soru_komutu(ctx):
    secilen = random.choice(soru_listesi)

    kart = discord.Embed(
        title="Günün İklim Sorusu (+" + str(SORU_PUANI) + " Puan)",
        description=secilen["soru"],
        color=discord.Color.gold()
    )

    gorunum = SoruButonu(secilen)
    gorunum.message = await ctx.send(embed=kart, view=gorunum)


@bot.command(name="profil")
async def profil_komutu(ctx):
    kisi = verileri_oku().get(str(ctx.author.id), {})
    puan = kisi.get("puan", 0) if isinstance(kisi, dict) else 0
    son_tarih = (kisi.get("son_tarih") or "Henüz Yok") if isinstance(kisi, dict) else "Henüz Yok"

    kart = discord.Embed(
        title=unvan_bul(puan) + " | " + ctx.author.display_name,
        color=discord.Color.dark_green()
    )
    kart.add_field(name="Son Görev Tarihi", value=son_tarih, inline=False)
    puan_alanlari_ekle(kart, puan)

    await ctx.send(embed=kart)


@bot.command(name="siralama")
async def siralama_komutu(ctx):
    hafta = hafta_kodu_str()

    liste = []
    for kisi in verileri_oku().values():
        if not isinstance(kisi, dict):
            continue
        haftalar = kisi.get("haftalar", {})
        hafta_puan = haftalar.get(hafta, 0) if isinstance(haftalar, dict) else 0
        if hafta_puan > 0:
            liste.append((hafta_puan, kisi.get("puan", 0), kisi.get("isim", "Oyuncu")))
    liste.sort(reverse=True)

    kart = discord.Embed(
        title="Haftalık Liderlik Tablosu (Tüm Sunucular)",
        description="Hafta: " + hafta,
        color=discord.Color.green()
    )

    if not liste:
        kart.add_field(name="Henüz Kayıt Yok", value="Bu hafta puan kazanan kimse görünmüyor.", inline=False)

    for sira, (hafta_puan, toplam_puan, isim) in enumerate(liste[:10], start=1):
        deger = str(hafta_puan) + " Haftalık Puan - " + unvan_bul(toplam_puan)
        kart.add_field(name=str(sira) + ". " + isim, value=deger, inline=False)

    await ctx.send(embed=kart)


if not DISCORD_TOKEN or DISCORD_TOKEN == "BURAYA_YENI_TOKENINI_YAZ":
    raise RuntimeError("DISCORD_TOKEN alanina yeni bot tokenini yazmalisin.")

bot.run(DISCORD_TOKEN)

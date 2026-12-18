import random
import json
import datetime
import discord
from discord.ext import commands
import os
import math


TOKEN = "token"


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
        "onlenen": "Tebrikler! Bir bitkinin susuz kalmasını önledin ve yeşil alanların büyümesini sağladın."
    },
    {
        "gorev": "Boş gördüğün toprak olan bir yere fidan dik",
        "puan": 25,
        "onlenen": "Tebrikler! Tüm canlıların yaşamasını sağlayan bir oksijen kaynağı oluşturdun."
    },
    {
        "gorev": "Çöplerini kağıt, cam, plastik, metal gibi türlere göre ayrıştır",
        "puan": 20,
        "onlenen": "Tebrikler! Geri dönüştürülebilecek bir atığın boşa gitmemesini sağladın."
    },
    {
        "gorev": "Bireysel araç kullanmak yerine toplu taşıma kullan",
        "puan": 25,
        "onlenen": "Tebrikler! Trafikteki bireysel araç yoğunluğunu ve kişi başı karbon salınımını azalttın."
    },
    {
        "gorev": "Tek kullanımlık plastik poşet kullanmak yerine bez çanta kullan",
        "puan": 20,
        "onlenen": "Tebrikler! Plastik atık oluşumunu ve doğada çok uzun süre kalacak bir kirliliği önledin."
    },
    {
        "gorev": "Tek kullanımlık pet şişe kullanmak yerine bir matara kullan",
        "puan": 15,
        "onlenen": "Tebrikler! Plastik atık oluşumunu ve doğada çok uzun süre kalacak bir kirliliği önledin."
    },
    {
        "gorev": "Kısa süreli duş al",
        "puan": 15,
        "onlenen": "Tebrikler! Temiz suyun boşa akmasını ve suyu ısıtmak için harcanan enerjinin boşa gitmesini önledin."
    },
    {
        "gorev": "Şarj aletini işin bitince prizden çek",
        "puan": 10,
        "onlenen": "Tebrikler! Cihaz şarj olmadığı halde boşa elektrik tüketimini ve gereksiz enerji harcanmasını önledin."
    },
    {
        "gorev": "Kağıtların iki yüzünü de kullan",
        "puan": 10,
        "onlenen": "Tebrikler! Gereksiz kağıt tüketimini ve yeni kağıt üretimi için kesilecek ağaç baskısını azalttın."
    },
    {
        "gorev": "Atık pilleri geri dönüşüm kutusuna at",
        "puan": 20,
        "onlenen": "Tebrikler! Ağır metallerin toprağa ve yeraltı sularına karışıp doğayı kirletmesini önledin."
    },
    {
        "gorev": "Bisiklet veya scooter kullan",
        "puan": 20,
        "onlenen": "Tebrikler! Motorlu taşıt emisyonunu ve hava kirliliğini artıracak gereksiz yakıt tüketimini önledin."
    },
    {
        "gorev": "Kıyafetleri tamir edip yeniden kullan",
        "puan": 15,
        "onlenen": "Tebrikler! Yeni tekstil ürünü üretiminde harcanan su ve boya kirliliğini, eski ürünün de çöpe gitmesini önledin."
    },
    {
        "gorev": "Buzdolabının kapağını uzun süre açık bırakma",
        "puan": 10,
        "onlenen": "Tebrikler! İçerideki soğuk havanın kaçmasını ve motorun daha fazla enerji harcayarak zorlanmasını önledin."
    },
    {
        "gorev": "Eski kitap veya eşyaları başkasıyla paylaş",
        "puan": 15,
        "onlenen": "Tebrikler! Henüz kullanılabilir eşyaların erken çöpe gitmesini ve yeni üretim kaynaklarının tüketilmesini önledin."
    },
    {
        "gorev": "Yemek yaparken tencerenin kapağını kapalı tut",
        "puan": 10,
        "onlenen": "Tebrikler! Isının dışarı kaçmasını önledin ve yemeğin daha kısa sürede, daha az enerjiyle pişmesini sağladın."
    },
    {
        "gorev": "Çevrede yerde gördüğün küçük bir çöpü toplayıp çöp kutusuna at",
        "puan": 15,
        "onlenen": "Tebrikler! Çöplerin rüzgar veya yağmurla doğaya, dere ve denizlere ulaşıp kirlilik yaratmasını önledin."
    }
]

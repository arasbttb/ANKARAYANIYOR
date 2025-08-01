import discord
from discord.ui import View, Button, Select, MentionableSelect
from discord import Interaction, SelectOption

class Question:
    def __init__(self, text, answer_id, *options):
        self.__text = text  
        self.__answer_id = answer_id  
        self.options = options  

    @property
    def text(self):
        return self.__text  

    def gen_buttons(self):
        buttons = [] 
        for index, option in enumerate(self.options):  
            if index == self.__answer_id: 
                style = discord.ButtonStyle.success  
                custom_id = f"correct_{index}" 
            else:
                style = discord.ButtonStyle.success  
                custom_id = f"wrong_{index}" 
            button = Button(label=option, style=style, custom_id=custom_id)  
            buttons.append(button)  
        return buttons  

quiz_questions = [
    Question("Kediler onları kimse görmediğinde ne yapar?", 1, "Uyurlar", "Espri yazarlar"),
    Question("Kediler sevgilerini nasıl ifade ederler?", 0, "Yüksek sesle mırıldanırlar", "Sevimli fotoğraflar", "Havlar"),
    Question("Kediler hangi kitapları okumayı sever?", 3, "Kişisel gelişim kitapları", "Zaman yönetimi: Günde 18 saat nasıl uyunur", "Sahibinizden 5 dakika erken uyumanın 101 yolu", "İnsan yönetimi rehberi"),
    Question("Kedin seni seviyor mu?", 1, "Evet", "Hayır", "Bilmiyorum", "Belki"),
    Question(
        "Peki hava senin için sana soğuk olmuyorsa onunda sana geri dömesi gerekir mi(Son biramın parasını bi' taksici verdi,\n"
        "Yaptığım tüm iyilikler bi' şekilde geldi\n"
        "Geri bana, sadece vakit geçiriyorum,\n"
        "Hep başa dönüyor, boşa dönüyor, başım dönüyor (ah),\n"
        "Çok salak oldu bizi durdurmayı deniyorlar,\n"
        "Yoksa da mutlu gibi görünmeyi iyi biliyorlar (ha),\n"
        "Bu serseriler beni niye, niye, niye deniyorlar?)",
        1,
        "Evet", "Hayır", "Bilmiyorum", "Belki"
    )
]

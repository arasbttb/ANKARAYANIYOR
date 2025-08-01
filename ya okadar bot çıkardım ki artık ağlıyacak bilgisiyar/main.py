import discord
from discord.ext import commands
from logic import quiz_questions
# Görev 7 - defaultdict komutunu içe aktarın
from collections import defaultdict
from config import token

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

user_responses = {}  # Kullanıcının hangi soruda olduğunu takip eder
# Görev 8 - Kullanıcı puanlarını kaydetmek için puan sözlüğünü oluşturun
user_scores = defaultdict(int)  # Varsayılan puan 0 olacak şekilde sözlük

async def send_question(ctx_or_interaction, user_id):
    question_index = user_responses[user_id]  # Kullanıcının şu anki soru indeksi
    question = quiz_questions[question_index]  # Soru nesnesini al
    buttons = question.gen_buttons()  # Butonları oluştur
    view = discord.ui.View()
    for button in buttons:
        view.add_item(button)  # Butonları view'e ekle

    # Mesajı gönder (komutla mı yoksa interaction ile mi geldiğine göre)
    if isinstance(ctx_or_interaction, commands.Context):
        await ctx_or_interaction.send(question.text, view=view)
    else:
        await ctx_or_interaction.followup.send(question.text, view=view)

@bot.event
async def on_ready():
    print(f'Yeni giriş: {bot.user}!')  # Bot açıldığında konsola yazdır

@bot.event
async def on_interaction(interaction):
    user_id = interaction.user.id
    if user_id not in user_responses:
        await interaction.response.send_message("Lütfen !start komutunu yazarak testi başlatın")
        return

    custom_id = interaction.data["custom_id"]
    if custom_id.startswith("correct"):
        await interaction.response.send_message("Doğru cevap!")
        # Görev 9 - Doğru cevap için kullanıcıya puan ekleyin
        user_scores[user_id] += 1  # Puanı 1 artır
    elif custom_id.startswith("wrong"):
        await interaction.response.send_message("Yanlış cevap!")

    # Görev 5 - soru sayacını ayarlayın
    user_responses[user_id] += 1  # Bir sonraki soruya geç

    # Görev 6 - kullanıcı tüm soruları yanıtladıysa sınav sonucuyla ilgili bir mesaj gönderin. Aksi takdirde, bir sonraki soruyu gönderin
    if user_responses[user_id] >= len(quiz_questions):
        score = user_scores[user_id]
        total = len(quiz_questions)
        await interaction.followup.send(f"Test tamamlandı! Toplam puanınız: {score}/{total}")
    else:
        await send_question(interaction, user_id)  # Bir sonraki soruyu gönder

@bot.command()
async def start(ctx):
    user_id = ctx.author.id
    if user_id not in user_responses:
        user_responses[user_id] = 0  # Kullanıcıyı başlat
        await send_question(ctx, user_id)  # İlk soruyu gönder
    await ctx.send("Test başlatıldı! Soruları yanıtlamak için butonlara tıklayın.")
    await ctx.message.add_reaction("✅")  # Başlangıç mesajına onay emojisi ekle  

bot.run(token)


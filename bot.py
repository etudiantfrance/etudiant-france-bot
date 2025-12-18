import os
import telebot
from openai import OpenAI

# ------------------------------
# ⚠️ Mets tes vraies clés ici
# ------------------------------
TELEGRAM_TOKEN = "8341379836:AAGlWkzUexZQlOFEW8ONQoaomsYrm0eF3Dg"
OPENAI_API_KEY = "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"

bot = telebot.TeleBot(TELEGRAM_TOKEN)
client = OpenAI(api_key=OPENAI_API_KEY)

# ------------------------------
# Message d’accueil personnalisé
# ------------------------------
WELCOME_MESSAGE = """
👋 Bonjour et bienvenue sur *ÉtudiAide Bot* !
Ton assistant étudiant en France 🇫🇷

Je peux t’aider à :
🟦 Gérer tes démarches administratives (CAF, Ameli, logement, préfecture…)
🟩 Rédiger et corriger tes documents (CV, lettres, mails…)
🟨 Trouver des bons plans étudiants (jobs, aides, réductions…)

Pour commencer, choisis un module ci-dessous ⬇️  
ou envoie simplement ton message !

💬 Je suis là pour rendre ta vie d’étudiant plus simple et rapide.
"""

# ------------------------------
# Commande /start
# ------------------------------
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(message.chat.id, WELCOME_MESSAGE, parse_mode="Markdown")

# ------------------------------
# Appel à OpenAI pour répondre
# ------------------------------
def ask_openai(question):
    completion = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "system",
                "content": """
Tu es ÉtudiAideBot, un assistant expert qui aide les étudiants en France.
Tu donnes des réponses simples, précises et utiles sur :
- CAF
- Logement
- Préfecture / titres de séjour
- Santé (Ameli)
- Jobs étudiants
- Bons plans
- Vie étudiante

Tu expliques les démarches étape par étape quand c’est nécessaire.
Tu restes poli, clair et concis.
"""
            },
            {
                "role": "user",
                "content": question
            }
        ]
    )

    return completion.choices[0].message.content

# ------------------------------
# Réponse à tous les messages
# ------------------------------
@bot.message_handler(func=lambda m: True)
def reply_to_user(message):
    try:
        user_text = message.text
        bot.send_chat_action(message.chat.id, "typing")

        ai_response = ask_openai(user_text)

        bot.send_message(message.chat.id, ai_response)
    except Exception as e:
        bot.send_message(message.chat.id, "❌ Une erreur est survenue. Réessaie !")

# ------------------------------
# Lancer le bot
# ------------------------------
bot.polling()

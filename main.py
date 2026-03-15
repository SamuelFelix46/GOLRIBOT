import os
import time
import ollama
from twitchio.ext import commands
from dotenv import load_dotenv

load_dotenv()


SYSTEM_PROMPT = """
Ici la data sur le live.
"""


QUESTION_KEYWORDS_FR = [
    'pourquoi', 'comment', 'quand', 'est-ce', 'combien',
    'où', 'quel', 'quelle', 'quels', 'quelles',
    'qui est', 'que fait', "c'est quoi", 'tu peux',
    'tu sais', 'tu connais', 'explique', 'dis-moi'
]

QUESTION_KEYWORDS_EN = [
    'why', 'how', 'when', 'what', 'where', 'which',
    'who', 'can you', 'do you', 'is it', 'are you'
]

QUESTION_KEYWORDS = QUESTION_KEYWORDS_FR + QUESTION_KEYWORDS_EN



class GolriverBot(commands.Bot):
    """Bot Twitch"""

    def __init__(self):
        super().__init__(
            token=os.getenv('TWITCH_TOKEN'),
            prefix='!',
            initial_channels=[os.getenv('TWITCH_CHANNEL', 'GOLRIVER_')]
        )
        self.bot_nick = os.getenv('BOT_NICK', 'GOLRIVER_BOT').lower()
        self.model = os.getenv('OLLAMA_MODEL', 'gemma3:12b')
        self.is_processing = False
        self.message_count = 0
        self.response_count = 0
        self.ignore_count = 0

    async def event_ready(self):
        print(f"""

    Bot      : {self.nick:<27} ║
    Canal    : {os.getenv('TWITCH_CHANNEL', 'GOLRIVER_'):<27} ║
    Modèle   : {self.model:<27} ║

        """)

    async def event_message(self, message):
        if message.author is None:
            return
        if message.author.name.lower() == self.bot_nick:
            return

        self.message_count += 1
        content = message.content.strip()


        if content.startswith(('!', '/', '.')):
            await self.handle_commands(message)
            return
        if len(content) < 3:
            return
        words = content.split()
        if all(word.isupper() and len(word) > 1 for word in words):
            return


        is_question = '?' in content
        if not is_question:
            content_lower = content.lower()
            is_question = any(kw in content_lower for kw in QUESTION_KEYWORDS)

        is_mentioned = self.bot_nick in content.lower()

        if (is_question or is_mentioned) and not self.is_processing:
            await self.process_ai_response(message)

    async def process_ai_response(self, message):
        """Envoie le message à Gemma 3 via Ollama et répond si pertinent."""
        self.is_processing = True
        start_time = time.time()

        try:
            response = ollama.chat(
                model=self.model,
                messages=[
                    {'role': 'system', 'content': SYSTEM_PROMPT},
                    {
                        'role': 'user',
                        'content': f"[Viewer: {message.author.name}] [Message: {message.content}]"
                    }
                ]
            )

            reply = response['message']['content'].strip()
            elapsed = round(time.time() - start_time, 2)

            if 'IGNORE' in reply.upper():
                self.ignore_count += 1
                print(f"Ignoré ({message.author.name}: {message.content[:50]}) [{elapsed}s]")
                return


            clean_reply = reply.replace('\n', ' ').replace('**', '').replace('*', '').replace('`', '').strip()
            if len(clean_reply) > 450:
                clean_reply = clean_reply[:447] + '...'

            await message.channel.send(f"@{message.author.name} {clean_reply}")
            self.response_count += 1
            print(f"[{elapsed}s] @{message.author.name} → {clean_reply[:80]}...")

        except Exception as e:
            print(f"Erreur Ollama : {e}")
        finally:
            self.is_processing = False

    @commands.command(name='stats')
    async def cmd_stats(self, ctx):
        await ctx.send(
            f"Stats : {self.message_count} messages lus | "
            f"{self.response_count} réponses | {self.ignore_count} ignorés"
        )

    @commands.command(name='ping')
    async def cmd_ping(self, ctx):
        await ctx.send("Pong ! Le bot est en ligne.")


if __name__ == "__main__":
    print("Démarrage de GOLRIBOT...")
    try:
        models = ollama.list()
        print(f"Ollama connecté — {len(models.get('models', []))} modèle(s)")
    except Exception as e:
        print(f"Impossible de se connecter à Ollama : {e}")
        print("   Lancez d'abord : ollama serve")
        exit(1)

    bot = GolriverBot()
    bot.run()

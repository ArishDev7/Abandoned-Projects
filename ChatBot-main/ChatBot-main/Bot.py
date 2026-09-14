
import os
import google.generativeai as genai
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
Bot = commands.Bot(command_prefix="!", intents=intents)

token = os.getenv('DISCORD_BOT_TOKEN')
api_key = os.getenv('GEMINI_API_KEY')

def mains():
    @Bot.event
    async def on_ready():
        await Bot.change_presence(status=discord.Status.do_not_disturb, activity=discord.Streaming(name='vscode', url="https://github.com/SStorm21"))
        print("Bot is Online \n -------------------")

    @Bot.command()
    async def i(ctx, *, input_):
        try:
            genai.configure(api_key=api_key)
            generation_config = {
                "temperature": 1,
                "top_p": 0.95,
                "top_k": 64,
                "max_output_tokens": 8192,
                "response_mime_type": "text/plain",
            }
            model = genai.GenerativeModel(model_name="gemini-1.5-flash", generation_config=generation_config)
            chat_session = model.start_chat(history=[])
            response = chat_session.send_message(input_)
            await ctx.send(response.text)
        except Exception as e:
            await ctx.send(f"Error: {str(e)}")
    
    Bot.run(token)

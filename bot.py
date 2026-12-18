import discord
from discord.ext import commands
from discord import app_commands
import random
from typing import Optional
from pathlib import Path
from bot_logic import gen_pass, flip_coin, gen_emodji
import os
import random
import requests
import asyncio

description = """An example bot to showcase the discord.ext.commands extension
module.

There are a number of utility commands being showcased here."""

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix='$', description=description, intents=intents)

# Eliminar el help predeterminado
bot.remove_command('help')


@bot.event
async def on_ready():
    assert bot.user is not None

    print(f'Logged in as {bot.user} (ID: {bot.user.id})')
    print('------')

    await bot.tree.sync()


# =====================================
# COMANDOS DEL PRIMER CODIGO
# =====================================

@bot.command()
async def add(ctx, left: int, right: int):
    """Adds two numbers together."""
    await ctx.send(left + right)


@bot.command()
async def roll(ctx, dice: str):
    """Rolls a dice in NdN format."""

    try:
        rolls, limit = map(int, dice.lower().split('d'))

        if rolls < 1 or limit < 1:
            await ctx.send("Los números deben ser mayores que cero.")
            return

        if rolls > 20 or limit > 1000:
            await ctx.send("Máximo 20 dados y 1000 caras por dado.")
            return

    except ValueError:
        await ctx.send('Formato incorrecto. Utiliza NdN, por ejemplo: 2d6')
        return

    result = ', '.join(
        str(random.randint(1, limit))
        for r in range(rolls)
    )

    await ctx.send(f"🎲 Resultado: {result}")


@bot.command(description='For when you wanna settle the score some other way')
async def choose(ctx, *choices: str):
    """Chooses between multiple choices."""
    await ctx.send(random.choice(choices))


@bot.command()
async def repeat(ctx, times: int, *, content='repeating...'):

    if times < 1 or times > 20:
        await ctx.send("Puedes repetir un mensaje entre 1 y 20 veces.")
        return

    for i in range(times):
        await ctx.send(content)


@bot.command()
async def joined(ctx, member: Optional[discord.Member] = None):

    if ctx.guild is None:
        await ctx.send("Este comando solo funciona dentro de un servidor.")
        return

    member = member or ctx.author

    if member.joined_at is None:
        await ctx.send("No se pudo obtener la fecha de ingreso.")
        return

    await ctx.send(
        f'{member.mention} se unió el '
        f'{discord.utils.format_dt(member.joined_at, style="F")}'
    )


@bot.group()
async def cool(ctx):
    """Says if a user is cool."""
    if ctx.invoked_subcommand is None:
        await ctx.send(f'No, {ctx.subcommand_passed} is not cool')


@cool.command(name='bot')
async def _bot(ctx):
    """Is the bot cool?"""
    await ctx.send('Yes, the bot is cool.')


# =====================================
# COMANDO MEM
# =====================================

@bot.command()
async def mem(ctx):
    memes = [
        archivo for archivo in os.listdir("images")
        if archivo.lower().endswith((".png", ".jpg", ".jpeg", ".gif"))
    ]

    if not memes:
        await ctx.send("No hay memes en la carpeta images.")
        return

    meme_random = random.choice(memes)
    ruta = os.path.join("images", meme_random)

    await ctx.send(file=discord.File(ruta))


# =====================================
# NUEVO COMANDO ANIMEMEME
# =====================================

@bot.command()
async def animememe(ctx):

    carpeta = Path(__file__).parent / "Memes sobre animes"

    if not carpeta.exists():
        await ctx.send("No se encontró la carpeta Memes sobre animes.")
        return

    memes = [
        archivo for archivo in carpeta.iterdir()
        if archivo.is_file()
        and archivo.suffix.lower() in (".png", ".jpg", ".jpeg", ".gif", ".webp")
    ]

    if not memes:
        await ctx.send("No hay memes en la carpeta Memes sobre animes.")
        return

    meme_random = random.choice(memes)

    await ctx.send(file=discord.File(str(meme_random)))


# =====================================
# COMANDOS DEL SEGUNDO CODIGO
# =====================================

@bot.command()
async def hello(ctx):
    await ctx.send(f'¡Hola, {ctx.author.mention}!')


@bot.command()
async def bye(ctx):
    await ctx.send("\U0001f642")


@bot.command()
async def password(ctx, length: int = 10):
    await ctx.send(gen_pass(length))


@bot.command()
async def coin(ctx):
    await ctx.send(flip_coin())


@bot.command()
async def emoji(ctx):
    await ctx.send(gen_emodji())


@bot.command()
async def send(ctx, *, text_to_send: str):
    await ctx.send(text_to_send)


# =====================================
# COMANDO POKEMON - POKEAPI
# =====================================

def get_pokemon_data(nombre):
    url = f'https://pokeapi.co/api/v2/pokemon/{nombre.lower()}'

    res = requests.get(url, timeout=10)

    if res.status_code == 404:
        return None

    res.raise_for_status()

    return res.json()


@bot.command()
async def pokemon(ctx, nombre: str):
    try:
        data = await asyncio.to_thread(get_pokemon_data, nombre)

    except requests.RequestException:
        await ctx.send("Error al conectar con PokéAPI.")
        return

    if data is None:
        await ctx.send("No se encontró ese Pokémon. Intenta con otro nombre.")
        return

    nombre_pokemon = data['name'].capitalize()
    numero = data['id']

    tipos = [
        tipo['type']['name'].capitalize()
        for tipo in data['types']
    ]

    imagen = (
        data.get('sprites', {})
        .get('other', {})
        .get('official-artwork', {})
        .get('front_default')
        or data['sprites'].get('front_default')
    )

    embed = discord.Embed(
        title=f"{nombre_pokemon} #{numero}",
        description=f"**Tipos:** {', '.join(tipos)}",
        color=discord.Color.blue()
    )

    if imagen:
        embed.set_image(url=imagen)

    await ctx.send(embed=embed)


# =====================================
# COMANDO EXPLICACION
# =====================================

@bot.command(name='Explicacion')
async def Explicacion(ctx):

    carpeta = Path(__file__).parent / "Imagenes del medio ambiente"

    embed = discord.Embed(
        title="🌍 ¿Por qué debemos evitar la contaminación?",
        description=(
            "La contaminación es uno de los problemas ambientales "
            "más importantes de nuestro planeta. Se produce cuando "
            "introducimos sustancias o residuos perjudiciales "
            "en el medio ambiente.\n\n"

            "**🌳 1. Protege la naturaleza**\n"
            "Evitar la contaminación ayuda a conservar los bosques, "
            "las plantas y los ecosistemas naturales.\n\n"

            "**🐬 2. Protege a los animales**\n"
            "Los residuos y plásticos pueden perjudicar a los animales "
            "terrestres y marinos, destruyendo sus hábitats.\n\n"

            "**💧 3. Mantiene el agua limpia**\n"
            "La contaminación del agua afecta a los ríos, mares, "
            "lagos y a los seres vivos que dependen de ellos.\n\n"

            "**🌬️ 4. Mejora la calidad del aire**\n"
            "Reducir el humo y los gases contaminantes contribuye "
            "a mantener un aire más limpio.\n\n"

            "**🌱 5. Conserva el suelo**\n"
            "Evitar arrojar basura y sustancias perjudiciales "
            "ayuda a proteger los terrenos y los cultivos.\n\n"

            "**♻️ ¿Qué podemos hacer?**\n"
            "• Separar y reciclar los residuos.\n"
            "• No arrojar basura en las calles.\n"
            "• Ahorrar agua y electricidad.\n"
            "• Reducir el uso de plásticos.\n"
            "• Plantar y cuidar árboles.\n"
            "• Mantener limpios nuestros espacios naturales.\n\n"

            "**¡Cuidar el planeta es responsabilidad de todos!** 🌎"
        ),
        color=discord.Color.green()
    )

    embed.set_footer(
        text="Pequeñas acciones pueden generar grandes cambios."
    )

    await ctx.send(embed=embed)

    if not carpeta.exists():
        await ctx.send(
            "No se encontró la carpeta Imagenes del medio ambiente."
        )
        return

    extensiones = (".png", ".jpg", ".jpeg", ".gif", ".webp")

    imagenes = [
        archivo for archivo in carpeta.iterdir()
        if archivo.is_file() and archivo.suffix.lower() in extensiones
    ]

    if not imagenes:
        await ctx.send(
            "No hay imágenes en la carpeta Imagenes del medio ambiente."
        )
        return

    for inicio in range(0, len(imagenes), 10):

        grupo = imagenes[inicio:inicio + 10]

        archivos = [
            discord.File(str(imagen))
            for imagen in grupo
        ]

        await ctx.send(files=archivos)


# =====================================
# COMANDO HELP
# =====================================

@bot.command()
async def help(ctx):
    await ctx.send(
        "Comandos con $\n"
        "`$hello - el bot te saluda`\n"
        "`$bye - el bot se despide`\n"
        "`$pass - contraseña aleatoria`\n"
        "`$coin - lanza una moneda`\n"
        "`$emoji - emoji al azar`\n"
        "`$add - suma dos números`\n"
        "`$roll - lanza dados`\n"
        "`$choose - elige una opción`\n"
        "`$repeat - repite un mensaje`\n"
        "`$joined - fecha de ingreso`\n"
        "`$mem - muestra un meme`\n"
        "`$animememe - muestra un meme de anime`\n"
        "`$pokemon - busca información de un Pokémon`\n"
        "`$Explicacion - explica por qué evitar la contaminación`\n"
        "`$cool bot - comprueba si el bot es cool`\n"
        "`$help - muestra esta lista`\n\n"
        "Comandos slash:\n"
        "/hello, /add, /password, /coin, /emoji, /send, /joined"
    )


# =====================================
# COMANDOS SLASH
# =====================================

@bot.tree.command()
async def slash_hello(interaction: discord.Interaction):
    """Te saluda"""
    await interaction.response.send_message(
        f'¡Hola, {interaction.user.mention}!'
    )


@bot.tree.command(name='add', description='Suma dos números')
@app_commands.describe(
    first_value='El primer número',
    second_value='El número que quieres sumarle',
)
async def slash_add(
    interaction: discord.Interaction,
    first_value: int,
    second_value: int
):
    await interaction.response.send_message(
        f'{first_value} + {second_value} = {first_value + second_value}'
    )


@bot.tree.command()
@app_commands.describe(length='Longitud de la contraseña (por defecto 10)')
async def slash_password(
    interaction: discord.Interaction,
    length: int = 10
):
    if length < 1 or length > 100:
        await interaction.response.send_message(
            "Elige una longitud entre 1 y 100.",
            ephemeral=True
        )
        return

    await interaction.response.send_message(gen_pass(length), ephemeral=True)


@bot.tree.command()
async def slash_coin(interaction: discord.Interaction):
    await interaction.response.send_message(flip_coin())


@bot.tree.command()
async def slash_emoji(interaction: discord.Interaction):
    await interaction.response.send_message(gen_emodji())


@bot.tree.command()
@app_commands.rename(text_to_send='texto')
@app_commands.describe(text_to_send='Texto que el bot enviará al canal')
async def slash_send(
    interaction: discord.Interaction,
    text_to_send: str
):
    await interaction.response.send_message(text_to_send)


@bot.tree.command()
@app_commands.describe(member='Miembro a consultar (por defecto, tú)')
async def slash_joined(
    interaction: discord.Interaction,
    member: Optional[discord.Member] = None
):
    member = member or interaction.user

    if member.joined_at is None:
        await interaction.response.send_message('No se pudo obtener la fecha.')
        return

    await interaction.response.send_message(
        f'{member} se unió {discord.utils.format_dt(member.joined_at)}'
    )


@bot.tree.context_menu(name='Fecha de ingreso')
async def show_join_date(
    interaction: discord.Interaction,
    member: discord.Member
):
    await interaction.response.send_message(
        f'{member} se unió {discord.utils.format_dt(member.joined_at)}'
    )


TOKEN = "Pon aqui el token tuyo para que funcione"

bot.run(TOKEN)

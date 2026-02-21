from pystyle import Colors
import os

os.system('cls')

width = os.get_terminal_size().columns

token = input(f"{' ' * ((width - 35) // 2)}Bot Token {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ").strip()
source_guild_id = input(f"{' ' * ((width - 35) // 2)}Source Guild ID {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ").strip()
target_guild_id = input(f"{' ' * ((width - 35) // 2)}Target Guild ID {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ").strip()

os.system('cls')

try:
    import discord
    import asyncio
    import logging
    from discord.ext import commands
    
    logging.getLogger('discord').setLevel(logging.CRITICAL)
    logging.getLogger('discord.http').setLevel(logging.CRITICAL)
    logging.getLogger('discord.gateway').setLevel(logging.CRITICAL)
    
    intents = discord.Intents.all()
    bot = commands.Bot(command_prefix="!", intents=intents)
    
    @bot.event
    async def on_ready():
        os.system('cls')
        print(f"\n{' ' * ((width - 35) // 2)}{Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Bot ready: {bot.user}")
        
        source_guild = bot.get_guild(int(source_guild_id))
        target_guild = bot.get_guild(int(target_guild_id))
        
        if not source_guild:
            print(f"{' ' * ((width - 35) // 2)}{Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Source guild not found")
            await bot.close()
            return
        
        if not target_guild:
            print(f"{' ' * ((width - 35) // 2)}{Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Target guild not found")
            await bot.close()
            return
        
        print(f"{' ' * ((width - 35) // 2)}{Colors.blue}[{Colors.reset}*{Colors.blue}]{Colors.reset} Cloning server...")
        
        # Delete target guild channels
        print(f"{' ' * ((width - 35) // 2)}{Colors.blue}[{Colors.reset}*{Colors.blue}]{Colors.reset} Deleting target channels...")
        await asyncio.gather(*[ch.delete() for ch in target_guild.channels], return_exceptions=True)
        
        # Delete target guild roles
        print(f"{' ' * ((width - 35) // 2)}{Colors.blue}[{Colors.reset}*{Colors.blue}]{Colors.reset} Deleting target roles...")
        await asyncio.gather(*[role.delete() for role in target_guild.roles if role.name != "@everyone" and not role.managed], return_exceptions=True)
        
        # Clone roles
        print(f"{' ' * ((width - 35) // 2)}{Colors.blue}[{Colors.reset}*{Colors.blue}]{Colors.reset} Cloning roles...")
        role_mapping = {}
        for role in reversed(source_guild.roles):
            if role.name != "@everyone":
                try:
                    new_role = await target_guild.create_role(
                        name=role.name,
                        permissions=role.permissions,
                        color=role.color,
                        hoist=role.hoist,
                        mentionable=role.mentionable
                    )
                    role_mapping[role.id] = new_role
                    print(f"{' ' * ((width - 35) // 2)}{Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Cloned role: {role.name}")
                except:
                    pass
        
        # Clone categories and channels
        print(f"{' ' * ((width - 35) // 2)}{Colors.blue}[{Colors.reset}*{Colors.blue}]{Colors.reset} Cloning channels...")
        category_mapping = {}
        
        for category in source_guild.categories:
            try:
                new_category = await target_guild.create_category(name=category.name, position=category.position)
                category_mapping[category.id] = new_category
                print(f"{' ' * ((width - 35) // 2)}{Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Cloned category: {category.name}")
            except:
                pass
        
        for channel in source_guild.channels:
            if isinstance(channel, discord.TextChannel) and not isinstance(channel, discord.CategoryChannel):
                try:
                    category = category_mapping.get(channel.category_id) if channel.category_id else None
                    await target_guild.create_text_channel(
                        name=channel.name,
                        category=category,
                        position=channel.position,
                        topic=channel.topic,
                        slowmode_delay=channel.slowmode_delay,
                        nsfw=channel.nsfw
                    )
                    print(f"{' ' * ((width - 35) // 2)}{Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Cloned text channel: {channel.name}")
                except:
                    pass
            
            elif isinstance(channel, discord.VoiceChannel):
                try:
                    category = category_mapping.get(channel.category_id) if channel.category_id else None
                    await target_guild.create_voice_channel(
                        name=channel.name,
                        category=category,
                        position=channel.position,
                        bitrate=channel.bitrate,
                        user_limit=channel.user_limit
                    )
                    print(f"{' ' * ((width - 35) // 2)}{Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Cloned voice channel: {channel.name}")
                except:
                    pass
        
        # Clone server settings
        try:
            await target_guild.edit(name=source_guild.name)
            print(f"{' ' * ((width - 35) // 2)}{Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Cloned server name")
        except:
            pass
        
        if source_guild.icon:
            try:
                icon_bytes = await source_guild.icon.read()
                await target_guild.edit(icon=icon_bytes)
                print(f"{' ' * ((width - 35) // 2)}{Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Cloned server icon")
            except:
                pass
        
        print(f"\n{' ' * ((width - 35) // 2)}{Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Server cloned successfully!")
        await bot.close()
    
    bot.run(token)
except ImportError:
    print(f"\n{' ' * ((width - 35) // 2)}{Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} discord.py not installed")
except KeyboardInterrupt:
    pass

input(f"\n{' ' * ((width - 35) // 2)}{Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Press Enter to return")

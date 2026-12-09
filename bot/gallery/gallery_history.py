import csv
import os
import re
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from discord import Message

from bot.context.setup import ctx

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
SPRITE_GALLERY_CSV = os.path.join(CURRENT_DIR, "..", "..", "data", "SpriteGalleryCredits.csv")
ASSETS_GALLERY_CSV = os.path.join(CURRENT_DIR, "..", "..", "data", "AssetsGalleryCredits.csv")

EST_TZ = ZoneInfo("America/New_York")
SPECIAL_CREDIT_KEYWORD_REGEX = r'(collab)|(concept)'


async def generate_sprite_gallery_credits_file():
    await generate_credits_file(sprite_gallery=True)


async def generate_assets_gallery_credits_file():
    await generate_credits_file(sprite_gallery=False)


async def generate_credits_file(sprite_gallery: bool):
    if sprite_gallery:
        message_list = await get_collab_sprite_gallery_messages()
        file_path = SPRITE_GALLERY_CSV
    else:
        message_list = await get_all_asset_gallery_messages()
        file_path = ASSETS_GALLERY_CSV

    with open(file_path, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Message text", "Original spriter", "Mentioned spriters"])
        for message in message_list:
            message_text = replace_message_mentions_with_usernames(message)
            original_user = extract_author_username(message)
            mentioned_users = format_message_mentions(message)
            writer.writerow([message_text, original_user, mentioned_users])


def replace_message_mentions_with_usernames(message: Message) -> str:
    if message.embeds:
        source_text = message.embeds[0].title
    else:
        source_text = message.content
    if not source_text:
        return ""
    new_content = (source_text.replace('\n', ' ').replace('\r', '')
                   .replace(',', '.').replace(';', '.'))
    for mention in message.mentions:
        new_content = new_content.replace(str(mention.id), mention.name)
    return new_content


def extract_author_username(message: Message) -> str:
    if message.embeds:
        return message.embeds[0].author.name + " (Zigpost)"
    else:
        return message.author.name


def format_message_mentions(message: Message) -> str:
    result = ''
    for user in message.mentions:
        if result != '':
            result += ', '
        result += user.name
    return result


async def get_collab_sprite_gallery_messages() -> list[Message]:
    result_list: list[Message] = []
    async for message in ctx().pif.gallery.history(after=first_day_of_previous_month(), limit=None,
                                                   before=first_day_of_current_month(), oldest_first=True):
        if message.embeds:
            message_content = message.embeds[0].title.lower()
        else:
            message_content = message.content.lower()
        if re.search(SPECIAL_CREDIT_KEYWORD_REGEX, message_content) is not None:
            result_list.append(message)
    return result_list


async def get_all_asset_gallery_messages() -> list[Message]:
    return [message async for message in
            ctx().pif.assets.history(after=first_day_of_previous_month(), limit=None,
                                     before=first_day_of_current_month(), oldest_first=True)]


def first_day_of_previous_month() -> datetime:
    last_sprite_pack_day = first_day_of_current_month() - timedelta(days=1)
    return datetime(last_sprite_pack_day.year, last_sprite_pack_day.month, 1, tzinfo=EST_TZ)


def first_day_of_current_month() -> datetime:
    # Gallery cutoff: Midnight EST when a new month starts
    now = datetime.now(EST_TZ)
    return datetime(now.year, now.month, 1, tzinfo=EST_TZ)
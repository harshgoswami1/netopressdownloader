"""
All-in-One Social Media Downloader Bot
Downloads content from Instagram, YouTube, and Facebook
"""

import os
import logging
from pathlib import Path
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes
)

from instagram_downloader import InstagramDownloader
from youtube_facebook_downloader import MultiPlatformDownloader

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Get bot token
BOT_TOKEN = os.getenv('INSTAGRAM_BOT_TOKEN')
INSTAGRAM_USERNAME = os.getenv('INSTAGRAM_USERNAME', '')
INSTAGRAM_PASSWORD = os.getenv('INSTAGRAM_PASSWORD', '')

# Initialize downloaders
instagram_downloader = InstagramDownloader(
    username=INSTAGRAM_USERNAME if INSTAGRAM_USERNAME else None,
    password=INSTAGRAM_PASSWORD if INSTAGRAM_PASSWORD else None
)
multi_downloader = MultiPlatformDownloader()


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /start command"""
    welcome_message = """
🎉 *All-in-One Downloader Bot में आपका स्वागत है!* 🎉

मैं **5 platforms** से content डाउनलोड कर सकता हूं:

📱 *Instagram:*
✅ Reels, Videos, Photos

🎥 *YouTube:*
✅ Videos, Shorts
✅ Audio only (MP3)

📘 *Facebook:*
✅ Videos, Reels

🐦 *Twitter/X:*
✅ Videos, GIFs

🎵 *TikTok:*
✅ Videos (No Watermark!)

📝 *कैसे उपयोग करें:*
बस मुझे link भेजें या:
• Video: सीधे link भेजें
• Audio only: `/audio` + link

⚡ *Features:*
• Highest quality downloads
• Audio extraction (MP3)
• TikTok watermark removal
• 5 platforms support

💡 Commands: /help | /audio

🏢 *NetoPress Agency द्वारा संचालित*
"""
    await update.message.reply_text(welcome_message, parse_mode='Markdown')


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /help command"""
    help_message = """
📖 *मदद - All-in-One Downloader Bot*

*Supported Platforms:*

1️⃣ *Instagram* 📱
• Reels, Videos, Photos
• Carousel posts
• Public content only

2️⃣ *YouTube* 🎥
• Videos (all qualities)
• YouTube Shorts
• Audio extraction

3️⃣ *Facebook* 📘
• Videos
• Reels
• Public posts

*कैसे डाउनलोड करें:*
1. App खोलें (Instagram/YouTube/Facebook)
2. जिस content को डाउनलोड करना है उसे खोलें
3. Share button (📤) पर क्लिक करें
4. "Copy Link" चुनें
5. Link को इस bot में paste करें
6. Wait करें, मैं डाउनलोड कर दूंगा! ⚡

*URL Examples:*
• Instagram: `instagram.com/reel/ABC123/`
• YouTube: `youtube.com/watch?v=ABC123`
• Facebook: `facebook.com/watch/?v=123456`

*नोट:*
⚠️ केवल public content डाउनलोड हो सकता है
⚠️ Copyright का ध्यान रखें

🚀 अब एक link भेजकर try करें!

🏢 *NetoPress Agency द्वारा संचालित*
"""
    await update.message.reply_text(help_message, parse_mode='Markdown')


async def audio_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /audio command for audio-only downloads"""
    if not context.args:
        await update.message.reply_text(
            "🎵 *Audio Download*\n\n"
            "कैसे use करें:\n"
            "`/audio` + link\n\n"
            "Example:\n"
            "`/audio https://youtube.com/watch?v=...`\n\n"
            "Supported:\n"
            "✅ YouTube\n"
            "✅ Facebook\n"
            "✅ Twitter\n"
            "✅ TikTok\n\n"
            "🏢 *NetoPress Agency*",
            parse_mode='Markdown'
        )
        return
    
    url = context.args[0]
    platform = detect_platform(url)
    
    if platform == 'unknown':
        await update.message.reply_text(
            "❌ *Invalid URL*\n\n"
            "Please send a valid link from:\n"
            "YouTube, Facebook, Twitter, or TikTok",
            parse_mode='Markdown'
        )
        return
    
    if platform == 'instagram':
        await update.message.reply_text(
            "❌ Instagram से audio extract नहीं कर सकते।\n\n"
            "Audio के लिए YouTube, Facebook, Twitter, या TikTok use करें।",
            parse_mode='Markdown'
        )
        return
    
    # Send processing message
    platform_emoji = {'youtube': '🎥', 'facebook': '📘', 'twitter': '🐦', 'tiktok': '🎵'}
    processing_msg = await update.message.reply_text(
        f"🎵 *{platform.title()} से audio extract हो रहा है...*\n"
        f"कृपया प्रतीक्षा करें।",
        parse_mode='Markdown'
    )
    
    try:
        await handle_multi_platform(update, processing_msg, url, platform, audio_only=True)
    except Exception as e:
        logger.error(f"Error in audio command: {e}")
        await processing_msg.edit_text(
            "❌ *Audio extraction में त्रुटि*\n\n"
            "कृपया पुनः प्रयास करें।",
            parse_mode='Markdown'
        )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle incoming messages with URLs"""
    message_text = update.message.text.strip()
    
    # Detect platform
    platform = detect_platform(message_text)
    
    if platform == 'unknown':
        await update.message.reply_text(
            "❌ *अमान्य URL*\n\n"
            "कृपया Instagram, YouTube, या Facebook का link भेजें।\n\n"
            "Examples:\n"
            "• `instagram.com/reel/...`\n"
            "• `youtube.com/watch?v=...`\n"
            "• `facebook.com/...`",
            parse_mode='Markdown'
        )
        return
    
    # Send processing message
    platform_emoji = {
        'instagram': '📱',
        'youtube': '🎥',
        'facebook': '📘',
        'twitter': '🐦',
        'tiktok': '🎵'
    }
    
    processing_msg = await update.message.reply_text(
        f"{platform_emoji.get(platform, '📥')} *{platform.title()} से डाउनलोड हो रहा है...*\n"
        f"कृपया प्रतीक्षा करें।",
        parse_mode='Markdown'
    )
    
    try:
        if platform == 'instagram':
            await handle_instagram(update, processing_msg, message_text)
        elif platform in ['youtube', 'facebook', 'twitter', 'tiktok']:
            await handle_multi_platform(update, processing_msg, message_text, platform)
            
    except Exception as e:
        logger.error(f"Error processing message: {e}")
        await processing_msg.edit_text(
            "❌ *त्रुटि हुई*\n\n"
            "कुछ गलत हो गया। कृपया:\n"
            "• URL जांचें\n"
            "• Content public है सुनिश्चित करें\n"
            "• पुनः प्रयास करें",
            parse_mode='Markdown'
        )


def detect_platform(url: str) -> str:
    """Detect which platform the URL is from"""
    url_lower = url.lower()
    
    if 'instagram.com' in url_lower:
        return 'instagram'
    elif 'youtube.com' in url_lower or 'youtu.be' in url_lower:
        return 'youtube'
    elif 'facebook.com' in url_lower or 'fb.watch' in url_lower:
        return 'facebook'
    elif 'twitter.com' in url_lower or 'x.com' in url_lower or 't.co' in url_lower:
        return 'twitter'
    elif 'tiktok.com' in url_lower or 'vm.tiktok.com' in url_lower:
        return 'tiktok'
    
    return 'unknown'


async def handle_instagram(update: Update, processing_msg, url: str):
    """Handle Instagram downloads"""
    # Validate URL
    is_valid, error_msg = instagram_downloader.validate_url(url)
    if not is_valid:
        await processing_msg.edit_text(error_msg)
        return
    
    # Check if story
    if instagram_downloader.is_story_url(url):
        await processing_msg.edit_text(
            "❌ *Story download currently not supported*\n\n"
            "Stories को डाउनलोड करने के लिए Instagram login configuration आवश्यक है।\n"
            "कृपया posts, reels, या videos का link भेजें।",
            parse_mode='Markdown'
        )
        return
    
    # Download
    success, file_paths, error_message = instagram_downloader.download_post(url)
    
    if not success:
        await processing_msg.edit_text(error_message)
        return
    
    # Send files
    content_type = instagram_downloader.get_content_type(url)
    type_emoji = {'reel': '🎬', 'post': '📸', 'video': '🎥'}.get(content_type, '📥')
    
    await processing_msg.edit_text(
        f"✅ *Download complete!*\n{type_emoji} भेजा जा रहा है...",
        parse_mode='Markdown'
    )
    
    files_sent = await send_media_files(update, file_paths, f"Instagram {content_type.title()}")
    
    await processing_msg.delete()
    
    if files_sent > 0:
        await update.message.reply_text(
            f"✅ *सफलतापूर्वक डाउनलोड हो गया!*\n\n"
            f"📊 {files_sent} फ़ाइल{'ें' if files_sent > 1 else ''} भेजी गई{'ं' if files_sent > 1 else ''}।\n\n"
            f"🏢 *NetoPress Agency*",
            parse_mode='Markdown'
        )
    
    # Cleanup
    instagram_downloader.cleanup(file_paths)


async def handle_multi_platform(update: Update, processing_msg, url: str, platform: str, audio_only: bool = False):
    """Handle YouTube, Facebook, Twitter, and TikTok downloads"""
    # Download
    success, file_path, error_message = multi_downloader.download(url, platform, audio_only)
    
    if not success:
        await processing_msg.edit_text(error_message)
        return
    
    # Send file
    platform_emoji = {'youtube': '🎥', 'facebook': '📘', 'twitter': '🐦', 'tiktok': '🎵'}
    content_type = "Audio (MP3)" if audio_only else "Video"
    
    await processing_msg.edit_text(
        f"✅ *Download complete!*\n{platform_emoji.get(platform, '📥')} भेजा जा रहा है...",
        parse_mode='Markdown'
    )
    
    files_sent = await send_media_files(update, [file_path], f"{platform.title()} {content_type}")
    
    await processing_msg.delete()
    
    if files_sent > 0:
        watermark_msg = "\n🎨 No Watermark!" if platform == 'tiktok' and not audio_only else ""
        await update.message.reply_text(
            f"✅ *सफलतापूर्वक डाउनलोड हो गया!*\n\n"
            f"{platform_emoji.get(platform, '📥')} {platform.title()} - {content_type}{watermark_msg}\n\n"
            f"🏢 *NetoPress Agency*",
            parse_mode='Markdown'
        )
    
    # Cleanup
    multi_downloader.cleanup([file_path])


async def send_media_files(update: Update, file_paths: list, caption_prefix: str) -> int:
    """Send media files to user"""
    files_sent = 0
    
    for file_path in file_paths:
        try:
            path = Path(file_path)
            
            # Skip metadata files
            if path.suffix in ['.txt', '.json', '.xz']:
                continue
            
            # Send video, audio, or photo
            if path.suffix == '.mp4':
                with open(file_path, 'rb') as video_file:
                    await update.message.reply_video(
                        video=video_file,
                        caption=f"{caption_prefix} - Highest Quality",
                        supports_streaming=True
                    )
                    files_sent += 1
            elif path.suffix == '.mp3':
                with open(file_path, 'rb') as audio_file:
                    await update.message.reply_audio(
                        audio=audio_file,
                        caption=f"{caption_prefix}"
                    )
                    files_sent += 1
            elif path.suffix in ['.jpg', '.jpeg', '.png']:
                with open(file_path, 'rb') as photo_file:
                    await update.message.reply_photo(
                        photo=photo_file,
                        caption=f"{caption_prefix} - Highest Quality"
                    )
                    files_sent += 1
                    
        except Exception as e:
            logger.error(f"Error sending file {file_path}: {e}")
            continue
    
    return files_sent


async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle errors"""
    logger.error(f"Update {update} caused error {context.error}")
    
    if update and update.message:
        await update.message.reply_text(
            "❌ *एक त्रुटि हुई*\n\n"
            "कृपया बाद में पुनः प्रयास करें।",
            parse_mode='Markdown'
        )


def main():
    """Start the bot"""
    if not BOT_TOKEN:
        logger.error("INSTAGRAM_BOT_TOKEN not found in .env file!")
        print("\n❌ Error: INSTAGRAM_BOT_TOKEN not found!")
        print("📝 Please:")
        print("1. Create a .env file")
        print("2. Add your bot token: INSTAGRAM_BOT_TOKEN=your_token_here")
        print("3. Get token from @BotFather on Telegram\n")
        return
    
    # Create application
    application = Application.builder().token(BOT_TOKEN).build()
    
    # Add handlers
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("audio", audio_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Add error handler
    application.add_error_handler(error_handler)
    
    # Start bot
    logger.info("🚀 All-in-One Downloader Bot starting...")
    print("\n" + "="*60)
    print("🎉 All-in-One Downloader Bot is running!")
    print("="*60)
    print("📱 Instagram | 🎥 YouTube | 📘 Facebook")
    print("🏢 Powered by NetoPress Agency")
    print("📱 Open Telegram and send /start to your bot")
    print("🔗 Send links from Instagram, YouTube, or Facebook")
    print("⏹️  Press Ctrl+C to stop the bot")
    print("="*60 + "\n")
    
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    main()

"""
Multi-language translations for the bot
"""

LANGUAGES = {
    'en': {
        'welcome': """
🎉 *Welcome to All-in-One Downloader Bot!* 🎉

I can download content from three platforms:

📱 *Instagram:*
✅ Reels
✅ Videos
✅ Photos
✅ Carousel Posts

🎥 *YouTube:*
✅ Videos (all qualities)
✅ Shorts
✅ Audio only option

📘 *Facebook:*
✅ Videos
✅ Reels
✅ Stories

📝 *How to use:*
Just send me any link:
• Instagram: `instagram.com/reel/...`
• YouTube: `youtube.com/watch?v=...`
• Facebook: `facebook.com/...`

⚡ *Features:*
• Highest quality downloads
• Fast processing
• Multi-language support

💡 Type /help for more information.
💡 Change language: /lang

🏢 *Powered by NetoPress Agency*
""",
        'help': """
📖 *Help - All-in-One Downloader Bot*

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

*How to Download:*
1. Open app (Instagram/YouTube/Facebook)
2. Find content to download
3. Click Share button (📤)
4. Select "Copy Link"
5. Paste link here
6. Wait, I'll download it! ⚡

*URL Examples:*
• Instagram: `instagram.com/reel/ABC123/`
• YouTube: `youtube.com/watch?v=ABC123`
• Facebook: `facebook.com/watch/?v=123456`

*Note:*
⚠️ Only public content can be downloaded
⚠️ Respect copyright

🏢 *Powered by NetoPress Agency*
""",
        'processing': "⏳ *Downloading from {}...*\nPlease wait.",
        'download_complete': "✅ *Download complete!*\n{} Sending...",
        'success': "✅ *Successfully downloaded!*\n\n📊 {} file{} sent.\n\n🏢 *NetoPress Agency*",
        'invalid_url': "❌ *Invalid URL*\n\nPlease send Instagram, YouTube, or Facebook link.",
        'error': "❌ *An error occurred*\n\nPlease try again later.",
        'story_not_supported': "❌ *Story download currently not supported*\n\nPlease send posts, reels, or videos link.",
        'language_select': "🌐 *Select Language / भाषा चुनें*\n\n/en - English\n/hi - हिंदी\n/es - Español\n/fr - Français\n/de - Deutsch\n/pt - Português\n/ru - Русский\n/ar - العربية",
        'language_changed': "✅ Language changed to English!\n\n🏢 *Powered by NetoPress Agency*"
    },
    'hi': {
        'welcome': """
🎉 *All-in-One Downloader Bot में आपका स्वागत है!* 🎉

मैं तीन platforms से content डाउनलोड कर सकता हूं:

📱 *Instagram:*
✅ Reels
✅ Videos
✅ Photos
✅ Carousel Posts

🎥 *YouTube:*
✅ Videos (सभी qualities)
✅ Shorts
✅ Audio only option

📘 *Facebook:*
✅ Videos
✅ Reels
✅ Stories

📝 *कैसे उपयोग करें:*
बस मुझे कोई भी link भेजें:
• Instagram: `instagram.com/reel/...`
• YouTube: `youtube.com/watch?v=...`
• Facebook: `facebook.com/...`

⚡ *Features:*
• Highest quality downloads
• Fast processing
• Multi-language support

💡 अधिक जानकारी के लिए /help टाइप करें।
💡 भाषा बदलें: /lang

🏢 *NetoPress Agency द्वारा संचालित*
""",
        'help': """
📖 *मदद - All-in-One Downloader Bot*

*Supported Platforms:*

1️⃣ *Instagram* 📱
• Reels, Videos, Photos
• Carousel posts
• केवल public content

2️⃣ *YouTube* 🎥
• Videos (सभी qualities)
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
5. Link को यहां paste करें
6. Wait करें, मैं डाउनलोड कर दूंगा! ⚡

*URL Examples:*
• Instagram: `instagram.com/reel/ABC123/`
• YouTube: `youtube.com/watch?v=ABC123`
• Facebook: `facebook.com/watch/?v=123456`

*नोट:*
⚠️ केवल public content डाउनलोड हो सकता है
⚠️ Copyright का ध्यान रखें

🏢 *NetoPress Agency द्वारा संचालित*
""",
        'processing': "⏳ *{} से डाउनलोड हो रहा है...*\nकृपया प्रतीक्षा करें।",
        'download_complete': "✅ *Download complete!*\n{} भेजा जा रहा है...",
        'success': "✅ *सफलतापूर्वक डाउनलोड हो गया!*\n\n📊 {} फ़ाइल{} भेजी गई{}।\n\n🏢 *NetoPress Agency*",
        'invalid_url': "❌ *अमान्य URL*\n\nकृपया Instagram, YouTube, या Facebook का link भेजें।",
        'error': "❌ *एक त्रुटि हुई*\n\nकृपया बाद में पुनः प्रयास करें।",
        'story_not_supported': "❌ *Story download currently not supported*\n\nकृपया posts, reels, या videos का link भेजें।",
        'language_select': "🌐 *Select Language / भाषा चुनें*\n\n/en - English\n/hi - हिंदी\n/es - Español\n/fr - Français\n/de - Deutsch\n/pt - Português\n/ru - Русский\n/ar - العربية",
        'language_changed': "✅ भाषा हिंदी में बदल गई!\n\n🏢 *NetoPress Agency द्वारा संचालित*"
    },
    'es': {
        'welcome': """
🎉 *¡Bienvenido a All-in-One Downloader Bot!* 🎉

Puedo descargar contenido de tres plataformas:

📱 *Instagram:*
✅ Reels
✅ Videos
✅ Fotos
✅ Publicaciones de carrusel

🎥 *YouTube:*
✅ Videos (todas las calidades)
✅ Shorts
✅ Solo audio

📘 *Facebook:*
✅ Videos
✅ Reels
✅ Historias

📝 *Cómo usar:*
Solo envíame cualquier enlace:
• Instagram: `instagram.com/reel/...`
• YouTube: `youtube.com/watch?v=...`
• Facebook: `facebook.com/...`

⚡ *Características:*
• Descargas de máxima calidad
• Procesamiento rápido
• Soporte multiidioma

💡 Escribe /help para más información.
💡 Cambiar idioma: /lang

🏢 *Desarrollado por NetoPress Agency*
""",
        'help': """
📖 *Ayuda - All-in-One Downloader Bot*

*Plataformas compatibles:*

1️⃣ *Instagram* 📱
• Reels, Videos, Fotos
• Publicaciones de carrusel
• Solo contenido público

2️⃣ *YouTube* 🎥
• Videos (todas las calidades)
• YouTube Shorts
• Extracción de audio

3️⃣ *Facebook* 📘
• Videos
• Reels
• Publicaciones públicas

*Cómo descargar:*
1. Abre la aplicación (Instagram/YouTube/Facebook)
2. Encuentra el contenido para descargar
3. Haz clic en el botón Compartir (📤)
4. Selecciona "Copiar enlace"
5. Pega el enlace aquí
6. ¡Espera, lo descargaré! ⚡

🏢 *Desarrollado por NetoPress Agency*
""",
        'processing': "⏳ *Descargando de {}...*\nPor favor espera.",
        'download_complete': "✅ *¡Descarga completa!*\n{} Enviando...",
        'success': "✅ *¡Descargado exitosamente!*\n\n📊 {} archivo{} enviado{}.\n\n🏢 *NetoPress Agency*",
        'invalid_url': "❌ *URL inválida*\n\nPor favor envía un enlace de Instagram, YouTube o Facebook.",
        'error': "❌ *Ocurrió un error*\n\nPor favor intenta de nuevo más tarde.",
        'story_not_supported': "❌ *Descarga de historias no compatible actualmente*\n\nPor favor envía enlaces de publicaciones, reels o videos.",
        'language_select': "🌐 *Select Language / भाषा चुनें*\n\n/en - English\n/hi - हिंदी\n/es - Español\n/fr - Français\n/de - Deutsch\n/pt - Português\n/ru - Русский\n/ar - العربية",
        'language_changed': "✅ ¡Idioma cambiado a Español!\n\n🏢 *Desarrollado por NetoPress Agency*"
    },
    'fr': {
        'welcome': """
🎉 *Bienvenue sur All-in-One Downloader Bot!* 🎉

Je peux télécharger du contenu de trois plateformes:

📱 *Instagram:*
✅ Reels
✅ Vidéos
✅ Photos
✅ Publications carrousel

🎥 *YouTube:*
✅ Vidéos (toutes qualités)
✅ Shorts
✅ Audio uniquement

📘 *Facebook:*
✅ Vidéos
✅ Reels
✅ Stories

📝 *Comment utiliser:*
Envoyez-moi simplement n'importe quel lien:
• Instagram: `instagram.com/reel/...`
• YouTube: `youtube.com/watch?v=...`
• Facebook: `facebook.com/...`

💡 Tapez /help pour plus d'informations.
💡 Changer de langue: /lang

🏢 *Propulsé par NetoPress Agency*
""",
        'processing': "⏳ *Téléchargement depuis {}...*\nVeuillez patienter.",
        'download_complete': "✅ *Téléchargement terminé!*\n{} Envoi...",
        'success': "✅ *Téléchargé avec succès!*\n\n📊 {} fichier{} envoyé{}.\n\n🏢 *NetoPress Agency*",
        'invalid_url': "❌ *URL invalide*\n\nVeuillez envoyer un lien Instagram, YouTube ou Facebook.",
        'error': "❌ *Une erreur s'est produite*\n\nVeuillez réessayer plus tard.",
        'language_select': "🌐 *Select Language / भाषा चुनें*\n\n/en - English\n/hi - हिंदी\n/es - Español\n/fr - Français\n/de - Deutsch\n/pt - Português\n/ru - Русский\n/ar - العربية",
        'language_changed': "✅ Langue changée en Français!\n\n🏢 *Propulsé par NetoPress Agency*"
    },
    'de': {
        'welcome': """
🎉 *Willkommen bei All-in-One Downloader Bot!* 🎉

Ich kann Inhalte von drei Plattformen herunterladen:

📱 *Instagram:*
✅ Reels
✅ Videos
✅ Fotos

🎥 *YouTube:*
✅ Videos (alle Qualitäten)
✅ Shorts

📘 *Facebook:*
✅ Videos
✅ Reels

📝 *Verwendung:*
Senden Sie mir einfach einen Link:
• Instagram: `instagram.com/reel/...`
• YouTube: `youtube.com/watch?v=...`
• Facebook: `facebook.com/...`

💡 Geben Sie /help für weitere Informationen ein.
💡 Sprache ändern: /lang

🏢 *Betrieben von NetoPress Agency*
""",
        'processing': "⏳ *Herunterladen von {}...*\nBitte warten.",
        'success': "✅ *Erfolgreich heruntergeladen!*\n\n🏢 *NetoPress Agency*",
        'invalid_url': "❌ *Ungültige URL*\n\nBitte senden Sie einen Instagram-, YouTube- oder Facebook-Link.",
        'language_select': "🌐 *Select Language / भाषा चुनें*\n\n/en - English\n/hi - हिंदी\n/es - Español\n/fr - Français\n/de - Deutsch\n/pt - Português\n/ru - Русский\n/ar - العربية",
        'language_changed': "✅ Sprache auf Deutsch geändert!\n\n🏢 *Betrieben von NetoPress Agency*"
    },
    'pt': {
        'welcome': """
🎉 *Bem-vindo ao All-in-One Downloader Bot!* 🎉

Posso baixar conteúdo de três plataformas:

📱 *Instagram:*
✅ Reels
✅ Vídeos
✅ Fotos

🎥 *YouTube:*
✅ Vídeos (todas as qualidades)
✅ Shorts

📘 *Facebook:*
✅ Vídeos
✅ Reels

📝 *Como usar:*
Apenas me envie qualquer link:
• Instagram: `instagram.com/reel/...`
• YouTube: `youtube.com/watch?v=...`
• Facebook: `facebook.com/...`

💡 Digite /help para mais informações.
💡 Mudar idioma: /lang

🏢 *Desenvolvido por NetoPress Agency*
""",
        'processing': "⏳ *Baixando de {}...*\nPor favor aguarde.",
        'success': "✅ *Baixado com sucesso!*\n\n🏢 *NetoPress Agency*",
        'invalid_url': "❌ *URL inválida*\n\nPor favor envie um link do Instagram, YouTube ou Facebook.",
        'language_select': "🌐 *Select Language / भाषा चुनें*\n\n/en - English\n/hi - हिंदी\n/es - Español\n/fr - Français\n/de - Deutsch\n/pt - Português\n/ru - Русский\n/ar - العربية",
        'language_changed': "✅ Idioma alterado para Português!\n\n🏢 *Desenvolvido por NetoPress Agency*"
    },
    'ru': {
        'welcome': """
🎉 *Добро пожаловать в All-in-One Downloader Bot!* 🎉

Я могу скачивать контент с трех платформ:

📱 *Instagram:*
✅ Reels
✅ Видео
✅ Фото

🎥 *YouTube:*
✅ Видео (все качества)
✅ Shorts

📘 *Facebook:*
✅ Видео
✅ Reels

📝 *Как использовать:*
Просто отправьте мне любую ссылку:
• Instagram: `instagram.com/reel/...`
• YouTube: `youtube.com/watch?v=...`
• Facebook: `facebook.com/...`

💡 Введите /help для получения дополнительной информации.
💡 Изменить язык: /lang

🏢 *Разработано NetoPress Agency*
""",
        'processing': "⏳ *Загрузка с {}...*\nПожалуйста, подождите.",
        'success': "✅ *Успешно загружено!*\n\n🏢 *NetoPress Agency*",
        'invalid_url': "❌ *Неверная ссылка*\n\nПожалуйста, отправьте ссылку Instagram, YouTube или Facebook.",
        'language_select': "🌐 *Select Language / भाषा चुनें*\n\n/en - English\n/hi - हिंदी\n/es - Español\n/fr - Français\n/de - Deutsch\n/pt - Português\n/ru - Русский\n/ar - العربية",
        'language_changed': "✅ Язык изменен на Русский!\n\n🏢 *Разработано NetoPress Agency*"
    },
    'ar': {
        'welcome': """
🎉 *مرحبًا بك في All-in-One Downloader Bot!* 🎉

يمكنني تنزيل المحتوى من ثلاث منصات:

📱 *Instagram:*
✅ Reels
✅ فيديوهات
✅ صور

🎥 *YouTube:*
✅ فيديوهات (جميع الجودات)
✅ Shorts

📘 *Facebook:*
✅ فيديوهات
✅ Reels

📝 *كيفية الاستخدام:*
فقط أرسل لي أي رابط:
• Instagram: `instagram.com/reel/...`
• YouTube: `youtube.com/watch?v=...`
• Facebook: `facebook.com/...`

💡 اكتب /help لمزيد من المعلومات.
💡 تغيير اللغة: /lang

🏢 *مدعوم من NetoPress Agency*
""",
        'processing': "⏳ *جاري التنزيل من {}...*\nيرجى الانتظار.",
        'success': "✅ *تم التنزيل بنجاح!*\n\n🏢 *NetoPress Agency*",
        'invalid_url': "❌ *رابط غير صالح*\n\nيرجى إرسال رابط Instagram أو YouTube أو Facebook.",
        'language_select': "🌐 *Select Language / भाषा चुनें*\n\n/en - English\n/hi - हिंदी\n/es - Español\n/fr - Français\n/de - Deutsch\n/pt - Português\n/ru - Русский\n/ar - العربية",
        'language_changed': "✅ تم تغيير اللغة إلى العربية!\n\n🏢 *مدعوم من NetoPress Agency*"
    }
}

# Default language
DEFAULT_LANGUAGE = 'hi'

def get_text(lang_code: str, key: str, **kwargs) -> str:
    """
    Get translated text
    
    Args:
        lang_code: Language code (en, hi, es, etc.)
        key: Translation key
        **kwargs: Format arguments
        
    Returns:
        Translated text
    """
    # Fallback to default language if not found
    if lang_code not in LANGUAGES:
        lang_code = DEFAULT_LANGUAGE
    
    # Get translation
    translations = LANGUAGES.get(lang_code, LANGUAGES[DEFAULT_LANGUAGE])
    text = translations.get(key, LANGUAGES[DEFAULT_LANGUAGE].get(key, key))
    
    # Format if needed
    if kwargs:
        try:
            return text.format(**kwargs)
        except:
            return text
    
    return text

"""
Multi-Platform Video & Audio Downloader Module
Downloads content from YouTube, Facebook, Twitter/X, and TikTok using yt-dlp
"""

import yt_dlp
import os
from pathlib import Path
from typing import Tuple, List, Optional
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class MultiPlatformDownloader:
    """Handle video and audio downloads from multiple platforms"""
    
    def __init__(self):
        """Initialize downloader"""
        # Create downloads directory
        self.download_dir = Path("downloads")
        self.download_dir.mkdir(exist_ok=True)
    
    def download(self, url: str, platform: str, audio_only: bool = False) -> Tuple[bool, str, str]:
        """
        Download video or audio from supported platforms
        
        Args:
            url: Content URL
            platform: 'youtube', 'facebook', 'twitter', or 'tiktok'
            audio_only: If True, download only audio as MP3
            
        Returns:
            Tuple of (success, file_path, error_message)
        """
        try:
            # Configure yt-dlp options based on download type
            if audio_only:
                ydl_opts = {
                    'format': 'bestaudio/best',
                    'postprocessors': [{
                        'key': 'FFmpegExtractAudio',
                        'preferredcodec': 'mp3',
                        'preferredquality': '192',
                    }],
                    'outtmpl': str(self.download_dir / '%(title)s.%(ext)s'),
                    'quiet': True,
                    'no_warnings': True,
                }
            else:
                # Video download options
                ydl_opts = {
                    'format': 'best[ext=mp4]/best',  # Best quality MP4
                    'outtmpl': str(self.download_dir / '%(title)s.%(ext)s'),
                    'quiet': True,
                    'no_warnings': True,
                    'extract_flat': False,
                }
                
                # TikTok specific: no watermark
                if platform == 'tiktok':
                    ydl_opts['format'] = 'best[ext=mp4]'
            
            # Download content
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                
                # Get filename (handle audio conversion)
                if audio_only:
                    # Audio file will have .mp3 extension
                    filename = ydl.prepare_filename(info)
                    filename = os.path.splitext(filename)[0] + '.mp3'
                else:
                    filename = ydl.prepare_filename(info)
                
                if not os.path.exists(filename):
                    return False, "", "❌ डाउनलोड में विफल। फ़ाइल नहीं मिली।"
                
                content_type = "audio" if audio_only else "video"
                logger.info(f"Successfully downloaded {platform} {content_type}: {filename}")
                return True, filename, ""
                
        except yt_dlp.utils.DownloadError as e:
            error_msg = str(e)
            if "Video unavailable" in error_msg or "not available" in error_msg:
                return False, "", "❌ Content उपलब्ध नहीं है। URL जांचें।"
            elif "Private" in error_msg:
                return False, "", "❌ यह प्राइवेट content है। पब्लिक content का URL भेजें।"
            elif "age" in error_msg.lower():
                return False, "", "❌ Age-restricted content। Download नहीं हो सकता।"
            else:
                logger.error(f"Download error: {e}")
                return False, "", f"❌ डाउनलोड में त्रुटि: {error_msg[:100]}"
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            return False, "", "❌ कुछ गलत हो गया। कृपया बाद में पुनः प्रयास करें।"
    
    def get_video_info(self, url: str) -> Optional[dict]:
        """
        Get video information without downloading
        
        Args:
            url: Video URL
            
        Returns:
            Dictionary with video info or None if error
        """
        try:
            ydl_opts = {
                'quiet': True,
                'no_warnings': True,
                'extract_flat': False,
            }
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                
                return {
                    'title': info.get('title', 'Unknown'),
                    'duration': info.get('duration', 0),
                    'thumbnail': info.get('thumbnail', ''),
                    'uploader': info.get('uploader', 'Unknown'),
                    'view_count': info.get('view_count', 0),
                }
        except Exception as e:
            logger.error(f"Error getting video info: {e}")
            return None
    
    def cleanup(self, file_paths: List[str]):
        """
        Clean up downloaded files
        
        Args:
            file_paths: List of file paths to delete
        """
        for file_path in file_paths:
            try:
                path = Path(file_path)
                if path.exists():
                    path.unlink()
                    logger.info(f"Cleaned up: {file_path}")
            except Exception as e:
                logger.error(f"Error cleaning up {file_path}: {e}")

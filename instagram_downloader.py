"""
Instagram Downloader Module
Downloads Instagram posts, reels, videos, photos, and stories using Instaloader
"""

import instaloader
import os
import re
from pathlib import Path
from typing import Optional, Tuple, List
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class InstagramDownloader:
    """Handle Instagram content downloads"""
    
    def __init__(self, username: Optional[str] = None, password: Optional[str] = None):
        """
        Initialize Instagram downloader
        
        Args:
            username: Instagram username (optional, required for stories)
            password: Instagram password (optional, required for stories)
        """
        self.loader = instaloader.Instaloader(
            download_videos=True,
            download_video_thumbnails=False,
            download_geotags=False,
            download_comments=False,
            save_metadata=False,
            compress_json=False,
            post_metadata_txt_pattern='',
            max_connection_attempts=3,
            quiet=True
        )
        
        self.username = username
        self.password = password
        self.is_logged_in = False
        
        # Create downloads directory
        self.download_dir = Path("downloads")
        self.download_dir.mkdir(exist_ok=True)
        
    def login(self) -> bool:
        """
        Login to Instagram (required for stories and private content)
        
        Returns:
            bool: True if login successful, False otherwise
        """
        if not self.username or not self.password:
            logger.warning("No credentials provided for login")
            return False
            
        try:
            self.loader.login(self.username, self.password)
            self.is_logged_in = True
            logger.info("Successfully logged in to Instagram")
            return True
        except Exception as e:
            logger.error(f"Login failed: {e}")
            return False
    
    def extract_shortcode(self, url: str) -> Optional[str]:
        """
        Extract Instagram shortcode from URL
        
        Args:
            url: Instagram URL
            
        Returns:
            Shortcode or None if invalid
        """
        # Patterns for different Instagram URL formats
        patterns = [
            r'instagram\.com/p/([A-Za-z0-9_-]+)',      # Posts
            r'instagram\.com/reel/([A-Za-z0-9_-]+)',   # Reels
            r'instagram\.com/tv/([A-Za-z0-9_-]+)',     # IGTV
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
        
        return None
    
    def is_story_url(self, url: str) -> bool:
        """Check if URL is a story URL"""
        return 'stories' in url.lower()
    
    def get_content_type(self, url: str) -> str:
        """
        Determine content type from URL
        
        Returns:
            'reel', 'post', 'story', or 'unknown'
        """
        if 'reel' in url:
            return 'reel'
        elif 'stories' in url:
            return 'story'
        elif '/p/' in url or '/tv/' in url:
            return 'post'
        return 'unknown'
    
    def download_post(self, url: str) -> Tuple[bool, List[str], str]:
        """
        Download Instagram post/reel
        
        Args:
            url: Instagram post/reel URL
            
        Returns:
            Tuple of (success, list of downloaded file paths, error message)
        """
        try:
            shortcode = self.extract_shortcode(url)
            if not shortcode:
                return False, [], "❌ अमान्य Instagram URL। कृपया एक वैध लिंक भेजें।"
            
            # Get post
            post = instaloader.Post.from_shortcode(self.loader.context, shortcode)
            
            # Download post - Instaloader saves files directly in target folder
            # Files are named like: 2026-02-07_04-33-53_UTC.mp4
            self.loader.download_post(post, target=str(self.download_dir))
            
            # Find downloaded files - they are directly in download_dir
            downloaded_files = []
            
            # Instaloader creates files with timestamp naming
            # Look for all media files in the download directory
            if self.download_dir.exists():
                # Look for video files first (for reels and videos)
                video_files = list(self.download_dir.glob("*.mp4"))
                if video_files:
                    # Sort by modification time to get the most recent
                    video_files.sort(key=lambda x: x.stat().st_mtime, reverse=True)
                    downloaded_files.extend([str(f) for f in video_files[:post.mediacount]])
                
                # Look for image files
                image_files = list(self.download_dir.glob("*.jpg")) + list(self.download_dir.glob("*.png")) + list(self.download_dir.glob("*.jpeg"))
                if image_files and not video_files:  # Only add images if no videos found
                    # Sort by modification time to get the most recent
                    image_files.sort(key=lambda x: x.stat().st_mtime, reverse=True)
                    downloaded_files.extend([str(f) for f in image_files[:post.mediacount]])
            
            # Log what we found for debugging
            logger.info(f"Download dir: {self.download_dir}")
            logger.info(f"Files found: {len(downloaded_files)}")
            if downloaded_files:
                for f in downloaded_files:
                    logger.info(f"  - {f}")
            
            if not downloaded_files:
                # List all files in directory for debugging
                all_files = list(self.download_dir.glob("*")) if self.download_dir.exists() else []
                logger.error(f"No media files found. All files in directory: {[str(f.name) for f in all_files if f.is_file()]}")
                return False, [], "❌ डाउनलोड में विफल। कोई फ़ाइल नहीं मिली।"
            
            content_type = self.get_content_type(url)
            logger.info(f"Successfully downloaded {content_type}: {shortcode}")
            
            return True, downloaded_files, ""
            
        except instaloader.exceptions.InstaloaderException as e:
            error_msg = str(e)
            if "404" in error_msg or "not found" in error_msg.lower():
                return False, [], "❌ पोस्ट नहीं मिला। कृपया URL जांचें।"
            elif "login" in error_msg.lower() or "private" in error_msg.lower():
                return False, [], "❌ यह प्राइवेट अकाउंट है। पब्लिक पोस्ट का URL भेजें।"
            else:
                logger.error(f"Instaloader error: {e}")
                return False, [], f"❌ डाउनलोड में त्रुटि: {error_msg}"
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            return False, [], "❌ कुछ गलत हो गया। कृपया बाद में पुनः प्रयास करें।"
    
    def download_story(self, username: str) -> Tuple[bool, List[str], str]:
        """
        Download Instagram stories (requires login)
        
        Args:
            username: Instagram username whose stories to download
            
        Returns:
            Tuple of (success, list of downloaded file paths, error message)
        """
        if not self.is_logged_in:
            if not self.login():
                return False, [], "❌ Stories डाउनलोड के लिए Instagram login आवश्यक है।"
        
        try:
            # Get profile
            profile = instaloader.Profile.from_username(self.loader.context, username)
            
            # Download stories
            downloaded_files = []
            download_path = self.download_dir / f"{username}_stories"
            download_path.mkdir(exist_ok=True)
            
            story_count = 0
            for story in self.loader.get_stories(userids=[profile.userid]):
                for item in story.get_items():
                    self.loader.download_storyitem(item, target=str(download_path))
                    story_count += 1
            
            if story_count == 0:
                return False, [], f"❌ @{username} की कोई story नहीं मिली।"
            
            # Find downloaded files
            video_files = list(download_path.glob("*.mp4"))
            image_files = list(download_path.glob("*.jpg")) + list(download_path.glob("*.png"))
            
            downloaded_files = [str(f) for f in video_files + image_files]
            
            logger.info(f"Successfully downloaded {story_count} stories from {username}")
            return True, downloaded_files, ""
            
        except Exception as e:
            logger.error(f"Story download error: {e}")
            return False, [], f"❌ Story डाउनलोड में त्रुटि: {str(e)}"
    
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
                    # Also remove parent directory if empty
                    if path.parent.exists() and not any(path.parent.iterdir()):
                        path.parent.rmdir()
            except Exception as e:
                logger.error(f"Error cleaning up {file_path}: {e}")
    
    def validate_url(self, url: str) -> Tuple[bool, str]:
        """
        Validate Instagram URL
        
        Args:
            url: URL to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not url:
            return False, "❌ कृपया एक URL भेजें।"
        
        if 'instagram.com' not in url:
            return False, "❌ यह Instagram URL नहीं है। कृपया एक वैध Instagram लिंक भेजें।"
        
        # Check if it's a supported URL type
        if self.is_story_url(url):
            return True, ""  # Stories are handled separately
        
        shortcode = self.extract_shortcode(url)
        if not shortcode:
            return False, "❌ अमान्य Instagram URL। Post, Reel, या Story का लिंक भेजें।"
        
        return True, ""

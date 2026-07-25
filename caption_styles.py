# caption_styles.py
"""
Modern Caption System with 6 Premium Styles
Complete working version - No startup issues
"""

from datetime import datetime
from typing import Dict, Optional, Union
import random

class CaptionStyles:
    """Modern caption styles collection"""
    
    @staticmethod
    def get_timestamp():
        return datetime.now().strftime("%d %b %Y • %I:%M %p")
    
    @staticmethod
    def human_readable_size(size_bytes):
        """Convert bytes to human readable format"""
        if size_bytes == 0:
            return "0 B"
        units = ['B', 'KB', 'MB', 'GB', 'TB']
        i = 0
        while size_bytes >= 1024 and i < len(units) - 1:
            size_bytes /= 1024
            i += 1
        return f"{size_bytes:.1f} {units[i]}"
    
    # File type configurations
    FILE_TYPES = {
        "video": {"icon": "🎬", "title": "VIDEO STREAM"},
        "pdf": {"icon": "📄", "title": "DOCUMENT"},
        "image": {"icon": "🖼️", "title": "VISUAL CONTENT"},
        "audio": {"icon": "🎵", "title": "AUDIO TRACK"},
        "zip": {"icon": "📦", "title": "ARCHIVE"},
        "html": {"icon": "🌐", "title": "WEB PAGE"},
        "other": {"icon": "📎", "title": "FILE"}
    }
    
    @classmethod
    def style_neon(cls, data: Dict) -> str:
        """🎆 NEON CYBERPUNK - Glowing dark theme"""
        file_type = data.get('type', 'video')
        style = cls.FILE_TYPES.get(file_type, cls.FILE_TYPES['other'])
        index = str(data.get('index', '001')).zfill(3)
        name = data.get('name', 'Untitled')
        batch = data.get('batch', 'Default Batch')
        credit = data.get('credit', '𝐈𝐓\'𝐬𝐆𝐎𝐋𝐔.™®')
        
        info_parts = []
        if data.get('size'): info_parts.append(f"📦 {data['size']}")
        if data.get('duration'): info_parts.append(f"⏱️ {data['duration']}")
        if data.get('quality'): info_parts.append(f"🎯 {data['quality']}")
        if data.get('pages'): info_parts.append(f"📑 {data['pages']}")
        if data.get('resolution'): info_parts.append(f"📐 {data['resolution']}")
        info_line = "  •  ".join(info_parts)
        
        return f"""
<b>✦═══════════════════════════════✦</b>
    <b>🎯 #{index}  {style['icon']}  {style['title']}</b>
    <b>✦═══════════════════════════════✦</b>

    <b>📌 TITLE</b>
    <code>{name}</code>

    <b>📚 BATCH</b>
    <b>{batch}</b>

    {f'    <b>📊 INFO</b>' if info_line else ''}
    {f'    <code>{info_line}</code>' if info_line else ''}

    <b>✦═══════════════════════════════✦</b>
    <b>⚡ UPLOADED BY</b>
    <b>{credit}</b>

    <b>🕐 {cls.get_timestamp()}</b>
<b>✦═══════════════════════════════✦</b>
"""
    
    @classmethod
    def style_glass(cls, data: Dict) -> str:
        """🪟 GLASSMORPHISM - Frosted glass premium"""
        file_type = data.get('type', 'video')
        style = cls.FILE_TYPES.get(file_type, cls.FILE_TYPES['other'])
        index = str(data.get('index', '001')).zfill(3)
        name = data.get('name', 'Untitled')
        batch = data.get('batch', 'Default Batch')
        credit = data.get('credit', '𝐈𝐓\'𝐬𝐆𝐎𝐋𝐔.™®')
        
        info_parts = []
        if data.get('size'): info_parts.append(f"<code>{data['size']}</code>")
        if data.get('duration'): info_parts.append(f"<code>{data['duration']}</code>")
        if data.get('quality'): info_parts.append(f"<code>{data['quality']}</code>")
        if data.get('resolution'): info_parts.append(f"<code>{data['resolution']}</code>")
        info_line = "  │  ".join(info_parts)
        
        return f"""
<b>╔═══════════════════════════════╗</b>
<b>║  #{index}  {style['icon']}  {style['title']}  </b>
<b>╠═══════════════════════════════╣</b>
<b>║</b>                                
<b>║  📋 TITLE</b>                        
<b>║  {name}</b>      
<b>║</b>                                
<b>║  📚 BATCH</b>                       
<b>║  {batch}</b>    
<b>║</b>                                
{f'<b>║  📊 DETAILS</b>' if info_parts else ''}                        
{f'<b>║  {info_line}</b>' if info_parts else ''}
<b>║</b>                                
<b>╠═══════════════════════════════╣</b>
<b>║  ⚡ {credit}</b>                    
<b>║  🕐 {cls.get_timestamp()}</b>        
<b>╚═══════════════════════════════╝</b>
"""
    
    @classmethod
    def style_minimal(cls, data: Dict) -> str:
        """💎 MINIMAL LUXURY - Clean elegant design"""
        file_type = data.get('type', 'video')
        style = cls.FILE_TYPES.get(file_type, cls.FILE_TYPES['other'])
        index = str(data.get('index', '001')).zfill(3)
        name = data.get('name', 'Untitled')
        batch = data.get('batch', 'Default Batch')
        credit = data.get('credit', '𝐈𝐓\'𝐬𝐆𝐎𝐋𝐔.™®')
        
        info_parts = []
        if data.get('size'): info_parts.append(f"<code>{data['size']}</code>")
        if data.get('duration'): info_parts.append(f"<code>{data['duration']}</code>")
        if data.get('quality'): info_parts.append(f"<code>{data['quality']}</code>")
        info_line = "  •  ".join(info_parts) if info_parts else ""
        
        return f"""
<b>─── ⌯ ──── ⌯ ──── ⌯ ───</b>
<b>  {style['icon']}  #{index}  {style['title']}</b>
<b>─── ⌯ ──── ⌯ ──── ⌯ ───</b>

<b>  ❝ {name} ❞</b>

<b>  ──── ════ ────</b>
<b>  📚 {batch}</b>
<b>  ──── ════ ────</b>

{f'  {info_line}' if info_line else ''}

<b>  ✦ {credit}</b>
<b>  ✦ {cls.get_timestamp()}</b>
"""
    
    @classmethod
    def style_bold(cls, data: Dict) -> str:
        """⚡ BOLD MODERN - High contrast bold design"""
        file_type = data.get('type', 'video')
        style = cls.FILE_TYPES.get(file_type, cls.FILE_TYPES['other'])
        index = str(data.get('index', '001')).zfill(3)
        name = data.get('name', 'Untitled')
        batch = data.get('batch', 'Default Batch')
        credit = data.get('credit', '𝐈𝐓\'𝐬𝐆𝐎𝐋𝐔.™®')
        
        info_parts = []
        if data.get('size'): info_parts.append(f"📦 {data['size']}")
        if data.get('duration'): info_parts.append(f"⏱️ {data['duration']}")
        if data.get('quality'): info_parts.append(f"🎯 {data['quality']}")
        if data.get('resolution'): info_parts.append(f"📐 {data['resolution']}")
        info_line = "  •  ".join(info_parts)
        
        return f"""
<b>▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰</b>
<b>  {style['icon']}  #{index}  {style['title']}</b>
<b>▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰</b>

<b>  ▸ {name}</b>

<b>  ▸ BATCH</b>
<b>  ▸ {batch}</b>

{f'  ▸ {info_line}' if info_line else ''}

<b>  ▸ UPLOADED BY</b>
<b>  ▸ {credit}</b>

<b>  ▸ {cls.get_timestamp()}</b>
<b>▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰</b>
"""
    
    @classmethod
    def style_social(cls, data: Dict) -> str:
        """📱 SOCIAL MEDIA - Instagram/Threads style"""
        file_type = data.get('type', 'video')
        style = cls.FILE_TYPES.get(file_type, cls.FILE_TYPES['other'])
        index = str(data.get('index', '001')).zfill(3)
        name = data.get('name', 'Untitled')
        batch = data.get('batch', 'Default Batch')
        credit = data.get('credit', '𝐈𝐓\'𝐬𝐆𝐎𝐋𝐔.™®')
        
        info_parts = []
        if data.get('size'): info_parts.append(data['size'])
        if data.get('duration'): info_parts.append(data['duration'])
        if data.get('quality'): info_parts.append(data['quality'])
        info_line = "  •  ".join(info_parts)
        
        return f"""
<b>✧━━━━━━━━━━━━━━━━━━━━✧</b>
    <b>{style['icon']}  #{index}  {style['title']}</b>
<b>✧━━━━━━━━━━━━━━━━━━━━✧</b>

<b>✨ {name}</b>

<b>📌 {batch}</b>

{f'<code>{info_line}</code>' if info_line else ''}

<b>━━━━━━━━━━━━━━━━━━━━</b>
<b>⚡ By {credit}</b>
<b>🕐 {cls.get_timestamp()}</b>
<b>━━━━━━━━━━━━━━━━━━━━</b>
"""
    
    @classmethod
    def style_retro(cls, data: Dict) -> str:
        """🕹️ RETRO ARCADE - 80s arcade vibe"""
        file_type = data.get('type', 'video')
        style = cls.FILE_TYPES.get(file_type, cls.FILE_TYPES['other'])
        index = str(data.get('index', '001')).zfill(3)
        name = data.get('name', 'Untitled')
        batch = data.get('batch', 'Default Batch')
        credit = data.get('credit', '𝐈𝐓\'𝐬𝐆𝐎𝐋𝐔.™®')
        
        info_parts = []
        if data.get('size'): info_parts.append(f"[{data['size']}]")
        if data.get('duration'): info_parts.append(f"[{data['duration']}]")
        if data.get('quality'): info_parts.append(f"[{data['quality']}]")
        info_line = "  ".join(info_parts)
        
        return f"""
<b>█▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀█</b>
<b>  {style['icon']}  #{index}  {style['title']}</b>
<b>█▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄█</b>

<b>  ▓▒░ {name} ░▒▓</b>

<b>  ▓▒░ BATCH ░▒▓</b>
<b>  ▓▒░ {batch} ░▒▓</b>

{f'  {info_line}' if info_line else ''}

<b>  ▓▒░ BY {credit} ░▒▓</b>
<b>  ▓▒░ {cls.get_timestamp()} ░▒▓</b>
<b>█▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀█</b>
"""


class ModernCaption:
    """Main caption generator with style selection"""
    
    STYLE_LIST = ["neon", "glass", "minimal", "bold", "social", "retro"]
    
    @staticmethod
    def get_random_style():
        return random.choice(ModernCaption.STYLE_LIST)
    
    @classmethod
    def generate(cls, data: Dict, style: str = None) -> str:
        """Generate caption with specified or random style"""
        if not style:
            style = cls.get_random_style()
        
        style_map = {
            "neon": CaptionStyles.style_neon,
            "glass": CaptionStyles.style_glass,
            "minimal": CaptionStyles.style_minimal,
            "bold": CaptionStyles.style_bold,
            "social": CaptionStyles.style_social,
            "retro": CaptionStyles.style_retro
        }
        
        generator = style_map.get(style, CaptionStyles.style_minimal)
        return generator(data)
    
    # ========== CONVENIENCE METHODS ==========
    
    @classmethod
    def video(cls, name: str, batch_name: str, index: int,
              credit: str, size: str = "", duration: str = "",
              quality: str = "", resolution: str = "", style: str = None) -> str:
        """Generate video caption"""
        return cls.generate({
            "type": "video",
            "name": name,
            "batch": batch_name,
            "index": index,
            "credit": credit,
            "size": size,
            "duration": duration,
            "quality": quality,
            "resolution": resolution
        }, style)
    
    @classmethod
    def pdf(cls, name: str, batch_name: str, index: int,
            credit: str, size: str = "", pages: int = None, style: str = None) -> str:
        """Generate PDF caption"""
        return cls.generate({
            "type": "pdf",
            "name": name,
            "batch": batch_name,
            "index": index,
            "credit": credit,
            "size": size,
            "pages": f"{pages} pages" if pages else ""
        }, style)
    
    @classmethod
    def image(cls, name: str, batch_name: str, index: int,
              credit: str, size: str = "", dimensions: str = "", style: str = None) -> str:
        """Generate image caption"""
        return cls.generate({
            "type": "image",
            "name": name,
            "batch": batch_name,
            "index": index,
            "credit": credit,
            "size": size,
            "resolution": dimensions
        }, style)
    
    @classmethod
    def audio(cls, name: str, batch_name: str, index: int,
              credit: str, size: str = "", duration: str = "",
              bitrate: str = "", style: str = None) -> str:
        """Generate audio caption"""
        return cls.generate({
            "type": "audio",
            "name": name,
            "batch": batch_name,
            "index": index,
            "credit": credit,
            "size": size,
            "duration": duration,
            "quality": bitrate
        }, style)
    
    @classmethod
    def zip(cls, name: str, batch_name: str, index: int,
            credit: str, size: str = "", files_count: int = None, style: str = None) -> str:
        """Generate ZIP caption"""
        return cls.generate({
            "type": "zip",
            "name": name,
            "batch": batch_name,
            "index": index,
            "credit": credit,
            "size": size,
            "quality": f"{files_count} files" if files_count else ""
        }, style)
    
    @classmethod
    def html(cls, name: str, batch_name: str, index: int,
             credit: str, size: str = "", style: str = None) -> str:
        """Generate HTML caption"""
        return cls.generate({
            "type": "html",
            "name": name,
            "batch": batch_name,
            "index": index,
            "credit": credit,
            "size": size
        }, style)
    
    @classmethod
    def completion(cls, batch_name: str, total: int, success: int,
                   failed: int, categories: Dict, credit: str) -> str:
        """Generate batch completion caption"""
        cat_icons = {
            "video": "🎬", "pdf": "📄", "image": "🖼️",
            "audio": "🎵", "html": "🌐", "zip": "📦", "other": "📎"
        }
        
        cat_lines = []
        for cat, count in categories.items():
            icon = cat_icons.get(cat, "📎")
            if count > 0:
                cat_lines.append(f"├ {icon} {cat.title():<10}: <code>{count}</code>")
        
        styles = [
            f"""
<b>╔═══════════════════════════════╗</b>
<b>║     ✅ PROCESS COMPLETED      ║</b>
<b>╠═══════════════════════════════╣</b>
<b>║</b>
<b>║  📚 BATCH</b>
<b>║  {batch_name}</b>
<b>║</b>
<b>║  🖇️ TOTAL    : <code>{total}</code></b>
<b>║  ✅ SUCCESS  : <code>{success}</code></b>
<b>║  ❌ FAILED   : <code>{failed}</code></b>
<b>║</b>
<b>║  📦 CATEGORY</b>
<b>║  {chr(10).join(cat_lines)}</b>
<b>║</b>
<b>╚═══════════════════════════════╝</b>
<b>  ⚡ {credit}  •  🕐 {CaptionStyles.get_timestamp()}</b>
""",
            f"""
<b>✧━━━━━━━━━━━━━━━━━━━━✧</b>
    <b>✅ PROCESS COMPLETED</b>
<b>✧━━━━━━━━━━━━━━━━━━━━✧</b>

<b>📚 {batch_name}</b>

<b>  🖇️ TOTAL    : <code>{total}</code></b>
<b>  ✅ SUCCESS  : <code>{success}</code></b>
<b>  ❌ FAILED   : <code>{failed}</code></b>

<b>━━━ 📦 CATEGORY ━━━</b>
{chr(10).join(cat_lines)}

<b>━━━━━━━━━━━━━━━━━━━━</b>
<b>⚡ {credit}  •  🕐 {CaptionStyles.get_timestamp()}</b>
"""
        ]
        return random.choice(styles).strip()
    
    @classmethod
    def progress(cls, current: int, total: int, speed: str,
                 percent: float, eta: str, name: str) -> str:
        """Generate progress caption"""
        bar_length = 15
        filled = int(bar_length * current / total)
        bar = "▓" * filled + "░" * (bar_length - filled)
        
        return f"""
<b>📥 Downloading...</b>

<blockquote>{name[:50]}</blockquote>

<b>╭────────────────────</b>
<b>├ 📦 Progress :</b> {bar}
<b>├ 📊 {percent:.1f}%</b>
<b>├ ⚡ Speed :</b> {speed}
<b>├ ⏱️ ETA :</b> {eta}
<b>├ 📎 {current}/{total}</b>
<b>╰────────────────────</b>
"""

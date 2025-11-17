"""
File Manager - مدیریت فایل‌های پروژه
این ماژول مسئول خواندن، نوشتن و مدیریت فایل‌های پروژه است
"""

import os
import json
from pathlib import Path
from typing import List, Dict, Optional


class FileManager:
    """کلاس مدیریت فایل‌های پروژه"""
    
    def __init__(self, project_root: str):
        """
        مقداردهی اولیه
        
        Args:
            project_root: مسیر ریشه پروژه
        """
        self.project_root = Path(project_root)
        self.ignored_dirs = {'.git', '__pycache__', 'node_modules', '.venv', 'venv'}
        self.ignored_files = {'.gitignore', '.env', '.DS_Store'}
        
    def get_project_structure(self) -> Dict:
        """
        دریافت ساختار کامل پروژه
        
        Returns:
            دیکشنری شامل ساختار فایل‌ها و فولدرها
        """
        structure = {
            "name": self.project_root.name,
            "path": str(self.project_root),
            "type": "directory",
            "children": []
        }
        
        self._build_tree(self.project_root, structure)
        return structure
    
    def _build_tree(self, path: Path, node: Dict):
        """
        ساخت درخت فایل‌ها (بازگشتی)
        
        Args:
            path: مسیر فعلی
            node: نود فعلی در درخت
        """
        try:
            items = sorted(path.iterdir(), key=lambda x: (x.is_file(), x.name))
            
            for item in items:
                # نادیده گرفتن فایل‌ها/فولدرهای خاص
                if item.name in self.ignored_files or item.name in self.ignored_dirs:
                    continue
                
                if item.is_file():
                    node["children"].append({
                        "name": item.name,
                        "path": str(item),
                        "type": "file",
                        "extension": item.suffix
                    })
                elif item.is_dir():
                    dir_node = {
                        "name": item.name,
                        "path": str(item),
                        "type": "directory",
                        "children": []
                    }
                    self._build_tree(item, dir_node)
                    node["children"].append(dir_node)
                    
        except PermissionError:
            pass
    
    def read_file(self, file_path: str) -> Optional[str]:
        """
        خواندن محتوای یک فایل
        
        Args:
            file_path: مسیر فایل
            
        Returns:
            محتوای فایل یا None در صورت خطا
        """
        try:
            path = Path(file_path)
            
            # فقط فایل‌های متنی
            text_extensions = {'.py', '.js', '.html', '.css', '.json', '.txt', '.md', '.yml', '.yaml'}
            
            if path.suffix.lower() not in text_extensions:
                return None
            
            with open(path, 'r', encoding='utf-8') as f:
                return f.read()
                
        except Exception as e:
            print(f"❌ خطا در خواندن فایل {file_path}: {e}")
            return None
    
    def write_file(self, file_path: str, content: str) -> bool:
        """
        نوشتن محتوا در فایل
        
        Args:
            file_path: مسیر فایل
            content: محتوای جدید
            
        Returns:
            True در صورت موفقیت
        """
        try:
            path = Path(file_path)
            
            # ساخت فولدر والد در صورت نیاز
            path.parent.mkdir(parents=True, exist_ok=True)
            
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)
            
            print(f"✅ فایل ذخیره شد: {file_path}")
            return True
            
        except Exception as e:
            print(f"❌ خطا در نوشتن فایل {file_path}: {e}")
            return False
    
    def get_all_code_files(self) -> List[Dict]:
        """
        دریافت تمام فایل‌های کد
        
        Returns:
            لیست فایل‌های کد با محتوا
        """
        code_extensions = {'.py', '.js', '.html', '.css', '.json'}
        files = []
        
        for ext in code_extensions:
            for file_path in self.project_root.rglob(f'*{ext}'):
                # نادیده گرفتن فولدرهای خاص
                if any(ignored in file_path.parts for ignored in self.ignored_dirs):
                    continue
                
                content = self.read_file(str(file_path))
                if content:
                    files.append({
                        "path": str(file_path),
                        "name": file_path.name,
                        "extension": ext,
                        "content": content,
                        "lines": len(content.split('\n'))
                    })
        
        return files
    
    def create_backup(self, file_path: str) -> bool:
        """
        ایجاد backup از فایل
        
        Args:
            file_path: مسیر فایل
            
        Returns:
            True در صورت موفقیت
        """
        try:
            path = Path(file_path)
            backup_path = path.with_suffix(path.suffix + '.backup')
            
            if path.exists():
                content = self.read_file(str(path))
                if content:
                    return self.write_file(str(backup_path), content)
            
            return False
            
        except Exception as e:
            print(f"❌ خطا در ایجاد backup: {e}")
            return False
    
    def get_project_context(self, max_files: int = 10) -> str:
        """
        دریافت context پروژه برای AI
        
        Args:
            max_files: حداکثر تعداد فایل برای نمایش
            
        Returns:
            متن خلاصه پروژه
        """
        files = self.get_all_code_files()[:max_files]
        
        context = "Project Structure:\n"
        context += f"Root: {self.project_root}\n\n"
        
        for file_info in files:
            context += f"File: {file_info['name']}\n"
            context += f"Path: {file_info['path']}\n"
            context += f"Lines: {file_info['lines']}\n"
            context += "-" * 50 + "\n"
        
        return context


# تست
if __name__ == "__main__":
    # تست با پوشه فعلی
    fm = FileManager(".")
    
    # نمایش ساختار
    structure = fm.get_project_structure()
    print("📁 Project Structure:")
    print(json.dumps(structure, indent=2, ensure_ascii=False))
    
    # نمایش فایل‌های کد
    print("\n📝 Code Files:")
    code_files = fm.get_all_code_files()
    for f in code_files:
        print(f"  - {f['name']} ({f['lines']} lines)")
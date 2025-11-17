"""
Main Backend - سرور اصلی
این فایل سرور FastAPI را راه‌اندازی می‌کند
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List, Dict
import uvicorn

from ai_client import AIClient
from file_manager import FileManager


# مدل‌های داده
class CodeRequest(BaseModel):
    """درخواست تولید کد"""
    description: str
    language: str = "python"
    file_path: Optional[str] = None


class FixRequest(BaseModel):
    """درخواست اصلاح کد"""
    file_path: str
    error_message: str


class FileContent(BaseModel):
    """محتوای فایل"""
    path: str
    content: str


# راه‌اندازی FastAPI
app = FastAPI(title="AranAI Backend", version="1.0.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ماژول‌ها
ai_client = AIClient()
file_manager = FileManager(".")  # پوشه فعلی


@app.get("/")
async def root():
    """صفحه اصلی"""
    return {
        "message": "AranAI Backend is running!",
        "version": "1.0.0",
        "status": "active"
    }


@app.get("/health")
async def health_check():
    """بررسی سلامت سیستم"""
    lm_studio_ok = ai_client.check_health()
    
    return {
        "backend": "ok",
        "lm_studio": "ok" if lm_studio_ok else "error",
        "status": "healthy" if lm_studio_ok else "degraded"
    }


@app.get("/project/structure")
async def get_project_structure():
    """دریافت ساختار پروژه"""
    try:
        structure = file_manager.get_project_structure()
        return structure
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/project/files")
async def get_code_files():
    """دریافت تمام فایل‌های کد"""
    try:
        files = file_manager.get_all_code_files()
        return {"files": files, "count": len(files)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/file/read")
async def read_file(path: str):
    """خواندن یک فایل"""
    content = file_manager.read_file(path)
    
    if content is None:
        raise HTTPException(status_code=404, detail="File not found or cannot be read")
    
    return {"path": path, "content": content}


@app.post("/file/write")
async def write_file(data: FileContent):
    """نوشتن در فایل"""
    success = file_manager.write_file(data.path, data.content)
    
    if not success:
        raise HTTPException(status_code=500, detail="Failed to write file")
    
    return {"status": "success", "path": data.path}


@app.post("/ai/generate")
async def generate_code(request: CodeRequest):
    """تولید کد با AI"""
    try:
        # دریافت context پروژه
        context = file_manager.get_project_context()
        
        # تولید کد
        code = ai_client.generate_code(
            description=request.description,
            language=request.language,
            context=context
        )
        
        if code is None:
            raise HTTPException(status_code=500, detail="AI failed to generate code")
        
        # ذخیره در فایل (اختیاری)
        if request.file_path:
            file_manager.write_file(request.file_path, code)
        
        return {
            "code": code,
            "language": request.language,
            "saved": request.file_path is not None
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/ai/fix")
async def fix_code(request: FixRequest):
    """اصلاح کد با خطا"""
    try:
        # خواندن فایل
        original_code = file_manager.read_file(request.file_path)
        
        if original_code is None:
            raise HTTPException(status_code=404, detail="File not found")
        
        # backup
        file_manager.create_backup(request.file_path)
        
        # اصلاح کد
        fixed_code = ai_client.fix_code(
            code=original_code,
            error_message=request.error_message,
            language="python"  # فعلاً فقط Python
        )
        
        if fixed_code is None:
            raise HTTPException(status_code=500, detail="AI failed to fix code")
        
        # ذخیره کد جدید
        file_manager.write_file(request.file_path, fixed_code)
        
        return {
            "status": "fixed",
            "path": request.file_path,
            "code": fixed_code
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# اجرا
if __name__ == "__main__":
    print("🚀 Starting AranAI Backend...")
    print("📍 Server: http://localhost:8000")
    print("📖 Docs: http://localhost:8000/docs")
    
    uvicorn.run(app, host="0.0.0.0", port=8000)
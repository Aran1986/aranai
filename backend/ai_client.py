"""
AI Client - ارتباط با LM Studio
این ماژول مسئول ارسال درخواست به LM Studio و دریافت پاسخ است
"""

import requests
import json
from typing import Optional, Dict, List


class AIClient:
    """کلاس مدیریت ارتباط با LM Studio API"""
    
    def __init__(self, base_url: str = "http://localhost:1234"):
        """
        مقداردهی اولیه
        
        Args:
            base_url: آدرس سرور LM Studio (پیش‌فرض: localhost:1234)
        """
        self.base_url = base_url
        self.api_url = f"{base_url}/v1/chat/completions"
        
    def send_prompt(
        self, 
        prompt: str, 
        system_message: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: int = 2000
    ) -> Optional[str]:
        """
        ارسال prompt به AI و دریافت پاسخ
        
        Args:
            prompt: متن درخواست
            system_message: پیام سیستم (اختیاری)
            temperature: میزان خلاقیت (0-1)
            max_tokens: حداکثر طول پاسخ
            
        Returns:
            پاسخ AI یا None در صورت خطا
        """
        messages = []
        
        # اضافه کردن system message
        if system_message:
            messages.append({
                "role": "system",
                "content": system_message
            })
        
        # اضافه کردن پیام کاربر
        messages.append({
            "role": "user",
            "content": prompt
        })
        
        # ساخت payload
        data = {
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens
        }
        
        try:
            # ارسال درخواست
            response = requests.post(self.api_url, json=data, timeout=120)
            response.raise_for_status()
            
            # استخراج پاسخ
            result = response.json()
            ai_response = result["choices"][0]["message"]["content"]
            
            return ai_response
            
        except requests.exceptions.RequestException as e:
            print(f"❌ خطا در ارتباط با LM Studio: {e}")
            return None
        except (KeyError, IndexError) as e:
            print(f"❌ خطا در پردازش پاسخ: {e}")
            return None
    
    def generate_code(
        self,
        description: str,
        language: str = "python",
        context: Optional[str] = None
    ) -> Optional[str]:
        """
        تولید کد براساس توضیحات
        
        Args:
            description: توضیحات کد مورد نظر
            language: زبان برنامه‌نویسی
            context: اطلاعات اضافی (مثل فایل‌های موجود)
            
        Returns:
            کد تولید شده یا None
        """
        system_msg = f"""You are an expert {language} programmer.
Generate clean, well-documented, and production-ready code.
Only output the code without explanations unless asked."""

        prompt = f"Generate {language} code for: {description}"
        
        if context:
            prompt += f"\n\nContext:\n{context}"
        
        return self.send_prompt(prompt, system_msg, temperature=0.3)
    
    def fix_code(
        self,
        code: str,
        error_message: str,
        language: str = "python"
    ) -> Optional[str]:
        """
        اصلاح کد با خطا
        
        Args:
            code: کد دارای خطا
            error_message: پیام خطا
            language: زبان برنامه‌نویسی
            
        Returns:
            کد اصلاح شده یا None
        """
        system_msg = f"""You are an expert {language} debugger.
Fix the code based on the error message.
Return ONLY the corrected complete code, nothing else."""

        prompt = f"""Fix this {language} code:
```{language}
{code}
```

Error:
{error_message}

Return the complete fixed code."""

        return self.send_prompt(prompt, system_msg, temperature=0.2)
    
    def check_health(self) -> bool:
        """
        بررسی سلامت اتصال به LM Studio
        
        Returns:
            True اگر سرور در دسترس باشد
        """
        try:
            response = requests.get(f"{self.base_url}/v1/models", timeout=5)
            return response.status_code == 200
        except:
            return False


# تست
if __name__ == "__main__":
    client = AIClient()
    
    # تست اتصال
    if client.check_health():
        print("✅ اتصال به LM Studio برقرار است")
        
        # تست تولید کد
        code = client.generate_code(
            "create a function that calculates fibonacci numbers",
            language="python"
        )
        
        if code:
            print("\n📝 کد تولید شده:")
            print(code)
    else:
        print("❌ LM Studio در دسترس نیست")
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
智慧算卦应用启动脚本
"""

import os
import sys
from dotenv import load_dotenv

def check_environment():
    """检查环境配置"""
    load_dotenv()
    
    required_vars = ['GOOGLE_CLIENT_ID', 'QWEN_API_KEY', 'SECRET_KEY']
    missing_vars = []
    
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        print("❌ 缺少必要的环境变量配置:")
        for var in missing_vars:
            print(f"   - {var}")
        print("\n请检查 .env 文件配置，参考 .env.example 文件")
        return False
    
    return True

def main():
    """主函数"""
    print("🔮 智慧算卦应用启动中...")
    
    # 检查环境配置
    if not check_environment():
        sys.exit(1)
    
    print("✅ 环境配置检查通过")
    
    # 导入并启动Flask应用
    try:
        from app import app
        print("🚀 应用启动成功!")
        print("📱 访问地址: http://localhost:5000")
        print("⏹️  按 Ctrl+C 停止应用")
        print("-" * 50)
        
        app.run(debug=True, host='0.0.0.0', port=5000)
        
    except ImportError as e:
        print(f"❌ 导入错误: {e}")
        print("请确保已安装所有依赖: pip install -r requirements.txt")
        sys.exit(1)
    except Exception as e:
        print(f"❌ 启动失败: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
from flask import Flask, request, jsonify, session, render_template
from flask_cors import CORS
import os
import json
import requests
from google.auth.transport import requests as google_requests
from google.oauth2 import id_token
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__, template_folder='static')
app.secret_key = os.getenv('SECRET_KEY', 'your-secret-key-here')
CORS(app)

# 配置
GOOGLE_CLIENT_ID = os.getenv('GOOGLE_CLIENT_ID')
QWEN_API_KEY = os.getenv('QWEN_API_KEY')
QWEN_API_URL = os.getenv('QWEN_API_URL', 'https://dashscope.aliyuncs.com/compatible-mode/v1')

# 存储用户使用次数（生产环境应使用数据库）
user_usage = {}

@app.route('/')
def index():
    user_email = session.get('user_email')
    remaining_uses = 3
    
    if user_email:
        remaining_uses = get_remaining_uses(session.get('user_id', 'anonymous'))
    
    return render_template('index.html', 
                         user_email=user_email,
                         remaining_uses=remaining_uses,
                         google_client_id=GOOGLE_CLIENT_ID)

# 配置静态文件路由
app.static_folder = 'static'
app.static_url_path = '/static'

@app.route('/generate_fortune', methods=['POST'])
def generate_fortune_route():
    data = request.json
    name = data.get('name')
    birthdate = data.get('birthdate')
    question = data.get('question', '综合运势')
    
    # 检查用户登录状态
    user_email = session.get('user_email')
    if not user_email:
        return jsonify({
            'success': False,
            'error': '请先登录'
        }), 401
    
    # 检查使用次数
    user_id = session.get('user_id')
    remaining_uses = get_remaining_uses(user_id)
    
    if remaining_uses <= 0:
        return jsonify({
            'success': False,
            'error': '今日使用次数已用完'
        }), 403
    
    # 更新使用次数
    if user_id not in user_usage:
        user_usage[user_id] = 0
    user_usage[user_id] += 1
    
    # 生成算卦结果
    try:
        fortune_result = generate_fortune(name, birthdate, question)
        
        if fortune_result:
            new_remaining_uses = get_remaining_uses(user_id)
            
            return jsonify({
                'success': True,
                'fortune': fortune_result,
                'remaining_uses': new_remaining_uses
            })
        else:
            return jsonify({
                'success': False,
                'error': '算卦服务暂时不可用，请稍后再试'
            }), 500
    except Exception as e:
        return jsonify({
            'success': False,
            'error': '算卦服务暂时不可用，请稍后再试'
        }), 500

@app.route('/auth/google', methods=['POST'])
def google_auth():
    credential = request.json.get('credential')
    
    try:
        # 验证Google ID token
        idinfo = id_token.verify_oauth2_token(
            credential, google_requests.Request(), GOOGLE_CLIENT_ID)
        
        user_id = idinfo['sub']
        email = idinfo['email']
        name = idinfo.get('name', email)
        
        # 保存用户信息到session
        session['user_id'] = user_id
        session['user_email'] = email
        session['user_name'] = name
        
        return jsonify({
            'success': True,
            'user': {
                'id': user_id,
                'email': email,
                'name': name
            },
            'remaining_uses': get_remaining_uses(user_id)
        })
    except ValueError:
        return jsonify({
            'success': False,
            'error': '无效的Google token'
        }), 400

@app.route('/logout', methods=['POST'])
def logout():
    session.clear()
    return jsonify({'success': True})

@app.route('/api/user/status')
def user_status():
    user_id = session.get('user_id')
    if user_id:
        return jsonify({
            'logged_in': True,
            'user': {
                'id': user_id,
                'email': session.get('email'),
                'name': session.get('name')
            },
            'remaining_uses': get_remaining_uses(user_id)
        })
    else:
        anonymous_count = session.get('anonymous_count', 0)
        return jsonify({
            'logged_in': False,
            'remaining_uses': 3 - anonymous_count
        })

def get_remaining_uses(user_id):
    if user_id == 'anonymous':
        anonymous_count = session.get('anonymous_count', 0)
        return 3 - anonymous_count
    else:
        used_count = user_usage.get(user_id, 0)
        return 10 - used_count

def generate_fortune(name, birthdate, question):
    # 构建算卦prompt
    prompt = f"""
你是一位经验丰富的算命大师，请为以下用户进行运势分析：

用户信息：
- 姓名：{name}
- 出生日期：{birthdate}
- 咨询问题：{question}

请针对用户的具体问题进行深入分析，并给出积极正面的建议：

1. 针对咨询问题的专项分析
2. 当前运势状况
3. 未来发展趋势
4. 具体行动建议
5. 注意事项和提醒

要求：
- 结果要积极正面，引人向善
- 给出具体可行的建议
- 语言要温和、有智慧
- 避免过于迷信的表述
- 重点强调个人努力的重要性
- 根据用户的具体问题进行针对性分析

请用中文回答，格式清晰。
"""
    
    try:
        headers = {
            'Authorization': f'Bearer {QWEN_API_KEY}',
            'Content-Type': 'application/json'
        }
        
        data = {
            'model': 'qwen-turbo',
            'input': {
                'messages': [
                    {'role': 'system', 'content': '你是一位智慧的人生导师，善于从传统文化角度给人积极的人生指导。'},
                    {'role': 'user', 'content': prompt}
                ]
            },
            'parameters': {
                'max_tokens': 1500,
                'temperature': 0.7
            }
        }
        
        response = requests.post(QWEN_API_URL, headers=headers, json=data)
        
        if response.status_code == 200:
            result = response.json()
            return result['output']['text']
        else:
            print(f"Qwen API error: {response.status_code} - {response.text}")
            raise Exception("Qwen API error")
            
    except Exception as e:
        # 如果Qwen API不可用，返回一个默认的积极回复
        return f"""
亲爱的{name}，

根据您的信息，我为您解读如下：

🌟 整体运势：您正处在人生的上升期，各方面都有不错的发展潜力。保持积极的心态，相信自己的能力。

💼 事业运势：工作上会有新的机遇出现，建议您主动学习新技能，提升自己的竞争力。

💰 财运：财运平稳，建议理性消费，可以考虑一些稳健的投资方式。

❤️ 感情运势：人际关系和谐，单身的朋友可能会遇到心仪的人，已有伴侣的要多沟通理解。

🏥 健康运势：身体状况良好，但要注意劳逸结合，保持规律的作息。

📚 学业运势：学习能力强，适合在这个时期充实自己，学习新知识。

🎯 近期建议：
1. 保持积极乐观的心态
2. 多与他人交流，扩展人脉
3. 注重身体健康，适当运动
4. 制定明确的目标并坚持执行

记住，命运掌握在自己手中，通过努力和智慧，您一定能创造美好的未来！
"""

if __name__ == '__main__':
    app.run(debug=True, port=5000)
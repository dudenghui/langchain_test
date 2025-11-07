import webbrowser
import os

html_content = """
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Apple 风格演示</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Open Sans', 'Helvetica Neue', sans-serif;
        }
        
        body {
            background-color: #f5f5f7;
            color: #1d1d1f;
            line-height: 1.5;
        }
        
        .hero {
            background: linear-gradient(135deg, #000428, #004e92);
            color: white;
            text-align: center;
            padding: 120px 20px;
        }
        
        .hero h1 {
            font-size: 5rem;
            font-weight: 700;
            letter-spacing: -0.02em;
            margin-bottom: 20px;
        }
        
        .hero p {
            font-size: 1.8rem;
            font-weight: 400;
            max-width: 800px;
            margin: 0 auto 40px;
        }
        
        .hero .cta-button {
            background: #0071e3;
            color: white;
            border: none;
            border-radius: 30px;
            padding: 15px 40px;
            font-size: 1.2rem;
            font-weight: 500;
            cursor: pointer;
            transition: all 0.3s ease;
        }
        
        .hero .cta-button:hover {
            background: #0077ed;
            transform: scale(1.05);
        }
        
        .features {
            max-width: 1200px;
            margin: 100px auto;
            padding: 0 20px;
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 40px;
        }
        
        .feature-card {
            background: white;
            border-radius: 18px;
            padding: 40px 30px;
            text-align: center;
            box-shadow: 0 5px 20px rgba(0, 0, 0, 0.05);
            transition: transform 0.3s ease;
        }
        
        .feature-card:hover {
            transform: translateY(-10px);
        }
        
        .feature-card h3 {
            font-size: 1.8rem;
            margin: 20px 0 15px;
            font-weight: 600;
        }
        
        .feature-card p {
            color: #86868b;
            font-size: 1.1rem;
        }
        
        .icon {
            font-size: 3rem;
        }
        
        .footer {
            background: #1d1d1f;
            color: #86868b;
            text-align: center;
            padding: 40px 20px;
            margin-top: 100px;
        }
        
        .footer p {
            font-size: 0.9rem;
        }
        
        @media (max-width: 768px) {
            .hero h1 {
                font-size: 3rem;
            }
            
            .hero p {
                font-size: 1.3rem;
            }
        }
    </style>
</head>
<body>
    <section class="hero">
        <h1>创新无止境</h1>
        <p>体验前所未有的科技魅力，感受设计与功能的完美融合</p>
        <button class="cta-button">立即探索</button>
    </section>
    
    <section class="features">
        <div class="feature-card">
            <div class="icon">⚡</div>
            <h3>极致性能</h3>
            <p>搭载最新处理器，性能提升50%，满足你对速度的所有想象</p>
        </div>
        
        <div class="feature-card">
            <div class="icon">🎨</div>
            <h3>精美设计</h3>
            <p>简约而不简单的设计理念，每一处细节都经过精心打磨</p>
        </div>
        
        <div class="feature-card">
            <div class="icon">🔋</div>
            <h3>持久续航</h3>
            <p>超长续航能力，让你告别电量焦虑，专注更重要的事</p>
        </div>
    </section>
    
    <footer class="footer">
        <p>© 2025 Apple Inc. 保留所有权利。</p>
        <p>这是一个演示页面，仅用于展示苹果风格的设计</p>
    </footer>
    
    <script>
        document.querySelector('.cta-button').addEventListener('click', function() {
            alert('感谢您的关注！这是一个演示页面。');
        });
        
        // 添加一些交互效果
        const cards = document.querySelectorAll('.feature-card');
        cards.forEach(card => {
            card.addEventListener('mouseenter', function() {
                this.style.boxShadow = '0 10px 30px rgba(0, 0, 0, 0.15)';
            });
            
            card.addEventListener('mouseleave', function() {
                this.style.boxShadow = '0 5px 20px rgba(0, 0, 0, 0.05)';
            });
        });
    </script>
</body>
</html>
"""

html_path = os.path.abspath("test.html")

try:
    # 1. 保存文件
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"HTML 文件已保存至：{html_path}")

    # 2. 打开浏览器
    webbrowser.open(html_path)
    print("已自动用默认浏览器打开网页")

except Exception as e:
    print(f"出错了：{e}")
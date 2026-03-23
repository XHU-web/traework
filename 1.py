from flask import Flask, render_template_string

app = Flask(__name__)

# ==========================================
# 数据配置区 (请在此处修改为你的真实信息)
# ==========================================
student_data = {
    # --- 一、核心必备信息 ---
    "basic_identity": {
        "name": "胡成",
        "nickname": "Xhu",
        "avatar_url": "https://via.placeholder.com/150?text=Photo",  # 替换为你的头像链接
        "tags": ["科成大学计算机专业大三", "前端开发学习者", "保研备考中"],
        "school_info": {
            "school": "科成大学",
            "college": "计算机科学与技术学院",
            "major": "软件工程专业",
            "grade": "2024级",
            "expected_grad": "2028年",
            "degree": "本科"
        },
        "skills": [
            {"name": "Python", "level": "熟练"},
            {"name": "JavaScript", "level": "掌握"},
            {"name": "SQL", "level": "掌握"},
            {"name": "HTML/CSS", "level": "基础"},
            {"name": "数据分析", "level": "了解"},
            {"name": "英语写作", "level": "熟练"}
        ],
        "core_courses": [
            {"name": "数据结构", "score": "92"},
            {"name": "操作系统", "score": "89"},
            {"name": "机器学习", "score": "95"},
            {"name": "计算机网络", "score": "88"}
        ],
        "contact": {
            "email": "liming@xxu.edu.cn",
            "github": "https://github.com/yourname",
            "wechat_note": "仅交流学习"
        }
    },

    # --- 二、进阶加分信息 ---
    "advanced_info": {
        "experiences": [
            {
                "role": "科协部长",
                "time": "2025.09 - 2028.06",
                "desc": "负责学院公众号运营，累计撰写推文20+篇，单篇最高阅读量5000+。"
            },
            {
                "role": "XX科技公司 产品部实习生",
                "time": "2024.07 - 2024.09",
                "desc": "参与用户调研，整理需求文档，协助完成后台管理系统原型设计。"
            },
            {
                "role": "课程设计：图书管理系统",
                "time": "2024.12",
                "desc": "技术栈：Java + MySQL。独立负责后端接口开发与数据库设计。"
            }
        ],
        "awards": [
            "全国大学生数学建模竞赛 省级二等奖 (2024)",
            "校级一等奖学金 (2024-2025学年)",
            "三好学生 (2025)",
            "CET-6 (580分)"
        ],
        "projects": [
            {
                "name": "校园二手交易平台原型",
                "tool": "Figma",
                "desc": "完成需求分析和高保真页面设计，输出交互文档。"
            },
            {
                "name": "基于机器学习的房价预测",
                "tool": "Python/Scikit-learn",
                "desc": "参与教授课题组辅助研究，负责数据清洗与特征工程。"
            }
        ],
        "learning_plan": "正在深入学习 JavaWeb 框架，计划于2025年考取软件设计师证书。"
    },

    # --- 三、个性化补充信息 ---
    "personal_info": {
        "hobbies": ["编程", "阅读", "校园跑", "辩论赛", "摄影"],
        "motto": "在学习中试错，在实践中成长。专注专业学习，也热爱校园生活。",
        "links": [
            {"name": "个人博客", "url": "#"},
            {"name": "知乎专栏", "url": "#"},
            {"name": "GitHub仓库", "url": "#"}
        ]
    }
}

# ==========================================
# HTML 模板 (内嵌在 Python 文件中)
# ==========================================
html_template = """
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ data.basic_identity.name }} - 个人主页</title>
    <style>
        :root {
            --primary-color: #2c3e50;
            --accent-color: #3498db;
            --bg-color: #f4f7f6;
            --card-bg: #ffffff;
            --text-color: #333;
            --text-light: #666;
        }
        body {
            font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
            line-height: 1.6;
            color: var(--text-color);
            background-color: var(--bg-color);
            margin: 0;
            padding: 0;
        }
        .container {
            max-width: 900px;
            margin: 40px auto;
            padding: 0 20px;
        }
        /* 头部样式 */
        header {
            background: var(--card-bg);
            padding: 40px;
            border-radius: 12px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.05);
            display: flex;
            align-items: center;
            gap: 30px;
            margin-bottom: 30px;
            flex-wrap: wrap;
        }
        .avatar {
            width: 120px;
            height: 120px;
            border-radius: 50%;
            object-fit: cover;
            border: 4px solid var(--accent-color);
        }
        .header-info h1 {
            margin: 0;
            color: var(--primary-color);
            font-size: 2.2em;
        }
        .header-info .nickname {
            color: var(--text-light);
            font-size: 1.1em;
            margin-left: 10px;
        }
        .tags {
            margin-top: 10px;
            display: flex;
            gap: 10px;
            flex-wrap: wrap;
        }
        .tag {
            background: #eef2f7;
            color: var(--accent-color);
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 0.9em;
            font-weight: 500;
        }
        .school-info {
            margin-top: 15px;
            font-size: 0.95em;
            color: var(--text-light);
        }

        /* 通用板块样式 */
        section {
            background: var(--card-bg);
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.03);
            margin-bottom: 25px;
        }
        h2 {
            border-left: 5px solid var(--accent-color);
            padding-left: 15px;
            color: var(--primary-color);
            margin-top: 0;
            font-size: 1.5em;
        }
        h3 {
            color: var(--primary-color);
            font-size: 1.2em;
            margin-bottom: 15px;
            border-bottom: 1px solid #eee;
            padding-bottom: 8px;
        }

        /* 技能网格 */
        .skills-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
            gap: 15px;
        }
        .skill-item {
            background: #f8f9fa;
            padding: 10px;
            border-radius: 6px;
            text-align: center;
        }
        .skill-name { font-weight: bold; display: block; }
        .skill-level { font-size: 0.85em; color: var(--text-light); }

        /* 课程列表 */
        .course-list {
            display: flex;
            gap: 15px;
            flex-wrap: wrap;
        }
        .course-item {
            background: #eef2f7;
            padding: 8px 15px;
            border-radius: 6px;
            font-size: 0.9em;
        }
        .score { font-weight: bold; color: var(--accent-color); }

        /* 经历卡片 */
        .experience-item, .project-item {
            margin-bottom: 20px;
            padding-bottom: 20px;
            border-bottom: 1px dashed #eee;
        }
        .experience-item:last-child, .project-item:last-child {
            border-bottom: none;
            margin-bottom: 0;
            padding-bottom: 0;
        }
        .exp-header {
            display: flex;
            justify-content: space-between;
            flex-wrap: wrap;
            margin-bottom: 5px;
        }
        .exp-role { font-weight: bold; font-size: 1.1em; }
        .exp-time { color: var(--text-light); font-size: 0.9em; }
        .exp-desc { color: var(--text-light); margin-top: 5px; }

        /* 奖项列表 */
        .award-list {
            list-style: none;
            padding: 0;
        }
        .award-list li {
            padding: 8px 0;
            position: relative;
            padding-left: 20px;
        }
        .award-list li::before {
            content: "🏆";
            position: absolute;
            left: 0;
            font-size: 0.9em;
        }

        /* 联系方式 */
        .contact-links a {
            color: var(--accent-color);
            text-decoration: none;
            margin-right: 15px;
            font-weight: 500;
        }
        .contact-links a:hover { text-decoration: underline; }

        /* 个性化部分 */
        .hobbies {
            display: flex;
            gap: 10px;
            flex-wrap: wrap;
            margin-bottom: 15px;
        }
        .hobby-tag {
            background: #fff3cd;
            color: #856404;
            padding: 5px 12px;
            border-radius: 15px;
            font-size: 0.9em;
        }
        .motto {
            font-style: italic;
            color: var(--text-light);
            border-left: 3px solid #ddd;
            padding-left: 15px;
            margin: 20px 0;
        }

        /* 响应式 */
        @media (max-width: 600px) {
            header { flex-direction: column; text-align: center; }
            .tags { justify-content: center; }
            .exp-header { flex-direction: column; }
        }
    </style>
</head>
<body>

<div class="container">
    <!-- 头部：核心身份 -->
    <header>
        <img src="{{ data.basic_identity.avatar_url }}" alt="头像" class="avatar">
        <div class="header-info">
            <h1>{{ data.basic_identity.name }} <span class="nickname">({{ data.basic_identity.nickname }})</span></h1>
            <div class="tags">
                {% for tag in data.basic_identity.tags %}
                <span class="tag">{{ tag }}</span>
                {% endfor %}
            </div>
            <div class="school-info">
                <p><strong>{{ data.basic_identity.school_info.school }}</strong> | {{ data.basic_identity.school_info.college }}</p>
                <p>{{ data.basic_identity.school_info.major }} | {{ data.basic_identity.school_info.grade }} | 预计{{ data.basic_identity.school_info.expected_grad }}毕业 ({{ data.basic_identity.school_info.degree }})</p>
            </div>
            <div class="contact-links" style="margin-top: 15px;">
                <a href="mailto:{{ data.basic_identity.contact.email }}">📧 {{ data.basic_identity.contact.email }}</a>
                {% if data.basic_identity.contact.github %}
                <a href="{{ data.basic_identity.contact.github }}" target="_blank">💻 GitHub</a>
                {% endif %}
                <span style="color:#666; font-size:0.9em;">💬 微信: {{ data.basic_identity.contact.wechat_note }}</span>
            </div>
        </div>
    </header>

    <!-- 核心能力 -->
    <section>
        <h2>💡 核心学习能力</h2>
        <h3>专业技能</h3>
        <div class="skills-grid">
            {% for skill in data.basic_identity.skills %}
            <div class="skill-item">
                <span class="skill-name">{{ skill.name }}</span>
                <span class="skill-level">{{ skill.level }}</span>
            </div>
            {% endfor %}
        </div>

        <h3 style="margin-top: 25px;">核心课程</h3>
        <div class="course-list">
            {% for course in data.basic_identity.core_courses %}
            <div class="course-item">{{ course.name }} <span class="score">({{ course.score }})</span></div>
            {% endfor %}
        </div>
    </section>

    <!-- 进阶加分：经历与成果 -->
    <section>
        <h2>🚀 实践与成果</h2>

        <h3>校园实践 / 经历</h3>
        {% for exp in data.advanced_info.experiences %}
        <div class="experience-item">
            <div class="exp-header">
                <span class="exp-role">{{ exp.role }}</span>
                <span class="exp-time">{{ exp.time }}</span>
            </div>
            <div class="exp-desc">{{ exp.desc }}</div>
        </div>
        {% endfor %}

        <h3>竞赛 / 获奖 / 证书</h3>
        <ul class="award-list">
            {% for award in data.advanced_info.awards %}
            <li>{{ award }}</li>
            {% endfor %}
        </ul>

        <h3>项目 / 科研作品</h3>
        {% for proj in data.advanced_info.projects %}
        <div class="project-item">
            <div class="exp-header">
                <span class="exp-role">{{ proj.name }} <span style="font-weight:normal; font-size:0.9em; color:#666;">| 工具: {{ proj.tool }}</span></span>
            </div>
            <div class="exp-desc">{{ proj.desc }}</div>
        </div>
        {% endfor %}

        <div style="margin-top: 20px; background: #f0f8ff; padding: 15px; border-radius: 8px;">
            <strong>📅 当前学习计划：</strong> {{ data.advanced_info.learning_plan }}
        </div>
    </section>

    <!-- 个性化补充 -->
    <section>
        <h2>✨ 关于我</h2>
        <div class="hobbies">
            {% for hobby in data.personal_info.hobbies %}
            <span class="hobby-tag">{{ hobby }}</span>
            {% endfor %}
        </div>
        <div class="motto">
            "{{ data.personal_info.motto }}"
        </div>
        <div>
            <strong>更多链接：</strong>
            {% for link in data.personal_info.links %}
            <a href="{{ link.url }}" target="_blank" style="color:var(--accent-color); text-decoration:none; margin-right:10px;">{{ link.name }} &rarr;</a>
            {% endfor %}
        </div>
    </section>

    <footer style="text-align: center; color: #999; font-size: 0.8em; padding: 20px 0;">
        <p>&copy; 2026 {{ data.basic_identity.name }}. All rights reserved. <br> 更新于：2026年3月</p>
    </footer>
</div>

</body>
</html>
"""


@app.route('/')
def home():
    return render_template_string(html_template, data=student_data)


if __name__ == '__main__':
    # debug=True 允许修改代码后自动刷新，方便开发
    app.run(debug=True, port=5000)
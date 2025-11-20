from django.shortcuts import render

def index(request):
    context = {
        "title": "Django example",
    }
    return render(request, "index.html", context)

def wordpress_inquiry(request):
    # WordPress FAQ and information
    faqs = [
        {
            "question": "什麼是 WordPress？",
            "answer": "WordPress 是一個開源的內容管理系統（CMS），最初設計用於部落格，現在已發展成為功能強大的網站建置平台。"
        },
        {
            "question": "如何安裝 WordPress？",
            "answer": "您可以透過以下方式安裝：1) 使用主機商提供的一鍵安裝工具，2) 手動下載 WordPress 並上傳到伺服器，3) 使用 Docker 容器。"
        },
        {
            "question": "WordPress 和 WordPress.com 有什麼不同？",
            "answer": "WordPress.org 提供免費的開源軟體，您需要自己的主機。WordPress.com 是託管服務，提供不同的付費方案。"
        },
        {
            "question": "如何選擇 WordPress 主題？",
            "answer": "選擇主題時應考慮：響應式設計、載入速度、客製化選項、安全性更新、以及與外掛的相容性。"
        },
        {
            "question": "什麼是 WordPress 外掛（Plugin）？",
            "answer": "外掛是擴充 WordPress 功能的程式碼包。您可以安裝外掛來新增各種功能，如 SEO 優化、聯絡表單、電子商務等。"
        },
        {
            "question": "如何保護 WordPress 網站安全？",
            "answer": "建議做法包括：定期更新 WordPress 及外掛、使用強密碼、安裝安全外掛、定期備份、使用 SSL 憑證。"
        }
    ]
    
    context = {
        "title": "WordPress 問題諮詢",
        "faqs": faqs,
    }
    return render(request, "wordpress_inquiry.html", context)

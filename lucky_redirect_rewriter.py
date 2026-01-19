import re
import json
import os

# ================= 配置区域 =================
# 1. 你可以直接把 fetch 代码粘贴到这里（如果 input.txt 不存在或为空）
# 或者直接运行脚本，它会尝试读取同目录下的 input.txt
fetch_code_template = r'''

'''

# 2. 设置重定向端口
REDIRECT_PORT = 44

# 3. 文件路径配置
INPUT_FILE = "input.txt"
OUTPUT_FILE = "output_fetch.txt"
# ===========================================

def transform_fetch(fetch_text: str, port: int) -> str:
    # 提取 "body": "...." 这一段（带外层引号）
    m = re.search(
        r'"body"\s*:\s*("(?:(?:[^"\\]|\\.)*)")',
        fetch_text,
        re.S
    )
    if not m:
        raise ValueError("未在 fetch 代码中找到 body 字段，请检查粘贴是否完整")

    body_literal_with_quotes = m.group(1)  # 形如 "{\"RuleName\":\"qwq-http\",...}"

    # 第一次 json.loads：
    #   JSON 字符串字面量 -> 里面真正的 JSON 文本
    body_json_text = json.loads(body_literal_with_quotes)

    # 第二次 json.loads：
    #   JSON 文本 -> Python 字典
    data = json.loads(body_json_text)

    # 修改 ProxyList：每个子规则都改成 https://<域名>:<端口> 的 redirect
    proxy_list = data.get("ProxyList", [])
    for proxy in proxy_list:
        domains = proxy.get("Domains") or []
        if not domains:
            # 没域名没法改成 https://<域名>:<端口>，跳过
            continue
        domain = domains[0]
        proxy["WebServiceType"] = "redirect"
        proxy["Locations"] = [f"https://{domain}:{port}"]

    # 把修改后的 data 再编码回去
    # 第一步：dict -> JSON 文本
    new_body_json_text = json.dumps(data, separators=(',', ':'), ensure_ascii=False)
    # 第二步：JSON 文本 -> JSON 字符串字面量（给 "body": "..." 用）
    new_body_literal_with_quotes = json.dumps(new_body_json_text)

    # 用新的 body 替换原来的 body
    start, end = m.start(1), m.end(1)
    new_fetch = fetch_text[:start] + new_body_literal_with_quotes + fetch_text[end:]

    return new_fetch

def main():
    content = ""
    
    # 尝试从文件读取
    if os.path.exists(INPUT_FILE):
        with open(INPUT_FILE, "r", encoding="utf-8") as f:
            content = f.read().strip()
    
    # 如果文件为空，则使用脚本内的模板
    if not content:
        content = fetch_code_template.strip()
    
    if not content:
        print(f"错误: 请在 {INPUT_FILE} 中放入 fetch 代码，或者修改脚本中的 fetch_code_template")
        return

    try:
        result = transform_fetch(content, REDIRECT_PORT)
        
        # 写入输出文件
        with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
            f.write(result)
        
        print(f"成功！处理后的 fetch 指令已存入: {OUTPUT_FILE}")
        print("你可以直接打开该文件并复制全部内容进行粘贴。")
        
    except Exception as e:
        print(f"处理失败: {e}")

if __name__ == "__main__":
    main()

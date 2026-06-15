# Lucky HTTP Redirect Rewriter

<!-- starswhere-docs-overview -->

## 项目概览

**定位**：一个 Python 批处理工具，用于重写或整理 Lucky 重定向配置文本。

**核心功能**：
- 读取输入文本并批量改写规则
- 输出 fetch/重定向相关结果
- 单文件脚本易于按规则调整
- 适合配置迁移和批量修正

**技术栈**：Python 标准库；建议通过 uv 运行。

**目录与模块**：`lucky_redirect_rewriter.py` 是处理入口；`input.txt` 和 `output_fetch.txt` 是样例输入输出。

**使用方式**：将待处理内容放入 `input.txt`，使用 `uv run lucky_redirect_rewriter.py` 生成结果。

**配置说明**：转换规则在脚本中定义，输入输出文件名可按需要调整。

**适用场景**：适合 Lucky 面板重定向配置迁移、批量清洗和格式修正。

**注意事项**：批量改写前建议备份原配置，避免错误规则影响线上流量。

<!-- /starswhere-docs-overview -->

这是一个为 [Lucky](https://github.com/gshang2017/lucky) 服务设计的快速 HTTP 重定向规则生成工具。它可以将 Lucky 面板中导出的 `fetch` 指令批量修改为重定向（Redirect）规则，并支持自定义重定向端口。

## 功能特点

- **批量转换**：自动将 `ProxyList` 中的所有子规则转换为 `redirect` 类型。
- **自定义端口**：支持全局设置重定向的目标端口（如 44, 443 等）。
- **多种输入方式**：支持通过 `input.txt` 文件读取或直接在脚本内粘贴代码。
- **自动输出**：处理后的 `fetch` 指令会自动保存到 `output_fetch.txt`，方便直接粘贴到浏览器控制台执行。

## 使用方法

1. **获取原始指令**：
   - 在 Lucky 面板的规则编辑页面，打开浏览器开发者工具（F12）。
   - 找到对应的更新请求，右键选择 `Copy` -> `Copy as fetch`。

2. **准备输入**：
   - 在脚本同级目录下创建 `input.txt`，并将复制的内容粘贴进去。
   - 或者直接编辑 `lucky_redirect_rewriter.py` 中的 `fetch_code_template` 变量。

3. **配置端口**（可选）：
   - 修改 `lucky_redirect_rewriter.py` 顶部的 `REDIRECT_PORT` 变量。

4. **运行脚本**：
   ```bash
   python lucky_redirect_rewriter.py
   ```

5. **应用更改**：
   - 打开生成的 `output_fetch.txt`，复制全部内容。
   - 回到 Lucky 面板页面，在浏览器控制台（Console）粘贴并回车执行。

## 注意事项

- 请确保粘贴的是完整的 `await fetch(...)` 代码。
- 转换前建议备份原始规则。

## 许可证

本项目采用 [MIT 许可证](LICENSE)。

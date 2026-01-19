# Lucky HTTP Redirect Rewriter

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

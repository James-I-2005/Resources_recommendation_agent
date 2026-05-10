# 代码解释文档模板

> 每次想让 AI 解释一个代码文件时，使用 `@explain_code_file` 调用此 prompt，
> 或者直接把下面的内容复制粘贴到对话框。

---

## 使用方式

在 Amazon Q 对话框输入：

```
@explain_code_file @你想解释的文件名
```

例如：
```
@explain_code_file @sentiment_analyzer.py
```

---

## Prompt 原文

```
请为我解释这个文件的代码逻辑，并生成一个文档保存到 doc/ 目录下。

要求：
- 目标读者是对Python高级特性和相关库几乎没有了解的初学者
- 语言简洁直白，避免堆砌术语
- 遇到任何不常见的语法、方法、概念都要解释清楚
- 适当使用举例说明（输入→输出的例子最佳）

文档结构必须按照以下顺序：

1. 这个文件是干什么的？
   - 一句话说清职责
   - 用比喻解释它在整个系统中的角色

2. 整体结构
   - 用树形图列出所有类和方法
   - 每个方法后面加一句话说明用途

3. 逐段解释
   - 每一个方法单独一节
   - 先说"作用"，再贴代码，再逐行解释
   - 遇到不常见语法（如 with open、.get()、insert() 等）单独解释
   - 每个方法至少给一个具体的输入→输出例子

4. 整体数据流
   - 用箭头图展示数据从进入到输出的完整路径

5. 总结表格
   - 列出所有方法、输入、输出
```

---

## 生成文档的命名规范

| 文件 | 生成的文档名 |
|------|-------------|
| `sentiment_analyzer.py` | `sentiment_analyzer_explained.md` |
| `urgency_detector.py` | `urgency_detector_explained.md` |
| `charity_agent.py` | `charity_agent_explained.md` |
| `resource_matcher.py` | `resource_matcher_explained.md` |
